from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime
import requests
import asyncio
import aiohttp


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Google Blogger API configuration
GOOGLE_API_KEY = os.environ.get('GOOGLE_BLOGGER_API_KEY')
BLOGGER_BLOG_ID = os.environ.get('BLOGGER_BLOG_ID')
BLOGGER_API_BASE_URL = "https://www.googleapis.com/blogger/v3"

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str

class BlogPost(BaseModel):
    id: str
    title: str
    content: str
    published: str
    updated: str
    url: str
    author: Optional[str] = None
    labels: Optional[List[str]] = []

class BlogPostSummary(BaseModel):
    id: str
    title: str
    content: str  # This will be truncated content
    published: str
    updated: str
    url: str
    author: Optional[str] = None
    labels: Optional[List[str]] = []

class BlogPostsResponse(BaseModel):
    posts: List[BlogPostSummary]
    total_posts: int
    page: int
    has_more: bool

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

# Blog API endpoints
async def fetch_blogger_data(url: str):
    """Helper function to fetch data from Blogger API"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    raise HTTPException(status_code=response.status, detail=f"Blogger API error: {response.status}")
    except aiohttp.ClientError as e:
        raise HTTPException(status_code=500, detail=f"Network error: {str(e)}")

def truncate_html_content(content: str, max_length: int = 300) -> str:
    """Truncate HTML content while preserving basic structure"""
    import re
    # Remove HTML tags for length calculation
    text_content = re.sub(r'<[^>]+>', '', content)
    if len(text_content) <= max_length:
        return content
    
    # Truncate and add ellipsis
    truncated_text = text_content[:max_length].rsplit(' ', 1)[0] + "..."
    return truncated_text

@api_router.get("/blog/posts", response_model=BlogPostsResponse)
async def get_blog_posts(page: int = 1, per_page: int = 9):
    """Get paginated blog posts from Blogger"""
    if not GOOGLE_API_KEY or not BLOGGER_BLOG_ID:
        raise HTTPException(status_code=500, detail="Blogger API configuration missing")
    
    try:
        start_index = (page - 1) * per_page
        url = f"{BLOGGER_API_BASE_URL}/blogs/{BLOGGER_BLOG_ID}/posts"
        params = {
            "key": GOOGLE_API_KEY,
            "maxResults": per_page,
            "startIndex": start_index,
            "status": "live"
        }
        
        url_with_params = f"{url}?" + "&".join([f"{k}={v}" for k, v in params.items()])
        blogger_response = await fetch_blogger_data(url_with_params)
        
        posts = []
        if "items" in blogger_response:
            for item in blogger_response["items"]:
                # Truncate content for summary
                truncated_content = truncate_html_content(item.get("content", ""), 300)
                
                post = BlogPostSummary(
                    id=item["id"],
                    title=item["title"],
                    content=truncated_content,
                    published=item["published"],
                    updated=item["updated"],
                    url=item["url"],
                    author=item.get("author", {}).get("displayName"),
                    labels=item.get("labels", [])
                )
                posts.append(post)
        
        total_posts = blogger_response.get("totalItems", 0)
        has_more = start_index + per_page < total_posts
        
        return BlogPostsResponse(
            posts=posts,
            total_posts=total_posts,
            page=page,
            has_more=has_more
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching blog posts: {str(e)}")

@api_router.get("/blog/posts/{post_id}", response_model=BlogPost)
async def get_blog_post(post_id: str):
    """Get a specific blog post by ID"""
    if not GOOGLE_API_KEY or not BLOGGER_BLOG_ID:
        raise HTTPException(status_code=500, detail="Blogger API configuration missing")
    
    try:
        url = f"{BLOGGER_API_BASE_URL}/blogs/{BLOGGER_BLOG_ID}/posts/{post_id}"
        params = {
            "key": GOOGLE_API_KEY
        }
        
        url_with_params = f"{url}?" + "&".join([f"{k}={v}" for k, v in params.items()])
        blogger_response = await fetch_blogger_data(url_with_params)
        
        return BlogPost(
            id=blogger_response["id"],
            title=blogger_response["title"],
            content=blogger_response["content"],
            published=blogger_response["published"],
            updated=blogger_response["updated"],
            url=blogger_response["url"],
            author=blogger_response.get("author", {}).get("displayName"),
            labels=blogger_response.get("labels", [])
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching blog post: {str(e)}")

@api_router.get("/blog/info")
async def get_blog_info():
    """Get blog information"""
    if not GOOGLE_API_KEY or not BLOGGER_BLOG_ID:
        raise HTTPException(status_code=500, detail="Blogger API configuration missing")
    
    try:
        url = f"{BLOGGER_API_BASE_URL}/blogs/{BLOGGER_BLOG_ID}"
        params = {
            "key": GOOGLE_API_KEY
        }
        
        url_with_params = f"{url}?" + "&".join([f"{k}={v}" for k, v in params.items()])
        blogger_response = await fetch_blogger_data(url_with_params)
        
        return {
            "id": blogger_response["id"],
            "name": blogger_response["name"],
            "description": blogger_response.get("description", ""),
            "url": blogger_response["url"],
            "posts": blogger_response.get("posts", {}).get("totalItems", 0)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching blog info: {str(e)}")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
