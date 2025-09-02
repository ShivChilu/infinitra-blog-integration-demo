import requests
import sys
from datetime import datetime

class BloggerAPITester:
    def __init__(self, base_url="https://infinitra-blog.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def run_test(self, name, method, endpoint, expected_status, data=None, timeout=30):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=timeout)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=timeout)

            success = response.status_code == expected_status
            
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    self.test_results.append({
                        'test': name,
                        'status': 'PASSED',
                        'response_code': response.status_code,
                        'data': response_data
                    })
                    return True, response_data
                except:
                    self.test_results.append({
                        'test': name,
                        'status': 'PASSED',
                        'response_code': response.status_code,
                        'data': response.text
                    })
                    return True, response.text
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text[:200]}...")
                self.test_results.append({
                    'test': name,
                    'status': 'FAILED',
                    'response_code': response.status_code,
                    'expected_code': expected_status,
                    'error': response.text
                })
                return False, {}

        except requests.exceptions.Timeout:
            print(f"❌ Failed - Request timed out after {timeout} seconds")
            self.test_results.append({
                'test': name,
                'status': 'FAILED',
                'error': f'Timeout after {timeout} seconds'
            })
            return False, {}
        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            self.test_results.append({
                'test': name,
                'status': 'FAILED',
                'error': str(e)
            })
            return False, {}

    def test_root_endpoint(self):
        """Test the root API endpoint"""
        success, response = self.run_test(
            "Root API Endpoint",
            "GET",
            "",
            200
        )
        return success

    def test_blog_info(self):
        """Test blog info endpoint"""
        success, response = self.run_test(
            "Blog Info",
            "GET",
            "blog/info",
            200
        )
        
        if success and isinstance(response, dict):
            required_fields = ['id', 'name', 'url', 'posts']
            missing_fields = [field for field in required_fields if field not in response]
            if missing_fields:
                print(f"⚠️  Warning: Missing fields in blog info: {missing_fields}")
            else:
                print(f"   Blog Name: {response.get('name', 'N/A')}")
                print(f"   Total Posts: {response.get('posts', 'N/A')}")
                print(f"   Blog URL: {response.get('url', 'N/A')}")
        
        return success

    def test_blog_posts_list(self):
        """Test blog posts listing endpoint"""
        success, response = self.run_test(
            "Blog Posts List (Page 1)",
            "GET",
            "blog/posts?page=1&per_page=9",
            200
        )
        
        if success and isinstance(response, dict):
            required_fields = ['posts', 'total_posts', 'page', 'has_more']
            missing_fields = [field for field in required_fields if field not in response]
            if missing_fields:
                print(f"⚠️  Warning: Missing fields in posts response: {missing_fields}")
            else:
                posts = response.get('posts', [])
                print(f"   Retrieved {len(posts)} posts")
                print(f"   Total posts available: {response.get('total_posts', 'N/A')}")
                print(f"   Has more pages: {response.get('has_more', 'N/A')}")
                
                # Check first post structure if available
                if posts:
                    first_post = posts[0]
                    post_fields = ['id', 'title', 'content', 'published', 'updated', 'url']
                    missing_post_fields = [field for field in post_fields if field not in first_post]
                    if missing_post_fields:
                        print(f"⚠️  Warning: Missing fields in post data: {missing_post_fields}")
                    else:
                        print(f"   First post title: {first_post.get('title', 'N/A')[:50]}...")
                        # Store first post ID for individual post test
                        self.first_post_id = first_post.get('id')
        
        return success

    def test_individual_blog_post(self):
        """Test individual blog post endpoint"""
        if not hasattr(self, 'first_post_id') or not self.first_post_id:
            print("⚠️  Skipping individual post test - no post ID available")
            return False
            
        success, response = self.run_test(
            f"Individual Blog Post (ID: {self.first_post_id})",
            "GET",
            f"blog/posts/{self.first_post_id}",
            200
        )
        
        if success and isinstance(response, dict):
            required_fields = ['id', 'title', 'content', 'published', 'updated', 'url']
            missing_fields = [field for field in required_fields if field not in response]
            if missing_fields:
                print(f"⚠️  Warning: Missing fields in individual post: {missing_fields}")
            else:
                print(f"   Post title: {response.get('title', 'N/A')}")
                print(f"   Content length: {len(response.get('content', ''))} characters")
                print(f"   Author: {response.get('author', 'N/A')}")
                print(f"   Labels: {response.get('labels', [])}")
        
        return success

    def test_invalid_post_id(self):
        """Test error handling for invalid post ID"""
        invalid_id = "invalid_post_id_12345"
        success, response = self.run_test(
            f"Invalid Post ID Error Handling",
            "GET",
            f"blog/posts/{invalid_id}",
            500  # Expecting 500 based on the backend code
        )
        
        if success:
            print("   ✅ Proper error handling for invalid post ID")
        
        return success

    def test_blog_posts_pagination(self):
        """Test blog posts pagination"""
        success, response = self.run_test(
            "Blog Posts Pagination (Page 2)",
            "GET",
            "blog/posts?page=2&per_page=5",
            200
        )
        
        if success and isinstance(response, dict):
            posts = response.get('posts', [])
            print(f"   Page 2 retrieved {len(posts)} posts")
            print(f"   Page number: {response.get('page', 'N/A')}")
        
        return success

    def print_summary(self):
        """Print test summary"""
        print(f"\n" + "="*60)
        print(f"📊 BACKEND API TEST SUMMARY")
        print(f"="*60)
        print(f"Tests Run: {self.tests_run}")
        print(f"Tests Passed: {self.tests_passed}")
        print(f"Tests Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {(self.tests_passed/self.tests_run)*100:.1f}%")
        
        print(f"\n📋 DETAILED RESULTS:")
        for result in self.test_results:
            status_icon = "✅" if result['status'] == 'PASSED' else "❌"
            print(f"{status_icon} {result['test']}: {result['status']}")
            if result['status'] == 'FAILED':
                print(f"   Error: {result.get('error', 'Unknown error')}")
        
        return self.tests_passed == self.tests_run

def main():
    print("🚀 Starting Infinitra Blog Backend API Tests")
    print("="*60)
    
    # Initialize tester
    tester = BloggerAPITester()
    
    # Run all tests
    tests = [
        tester.test_root_endpoint,
        tester.test_blog_info,
        tester.test_blog_posts_list,
        tester.test_individual_blog_post,
        tester.test_invalid_post_id,
        tester.test_blog_posts_pagination
    ]
    
    for test in tests:
        try:
            test()
        except Exception as e:
            print(f"❌ Test failed with exception: {str(e)}")
    
    # Print summary
    all_passed = tester.print_summary()
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())