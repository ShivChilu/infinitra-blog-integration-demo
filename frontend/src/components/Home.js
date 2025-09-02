import React from "react";

const Home = () => {
  return (
    <div className="bg-gray-50">
      {/* Hero Section */}
      <section className="bg-gradient-to-br from-gray-900 via-blue-900 to-gray-900 text-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24">
          <div className="text-center">
            <h1 className="text-5xl md:text-6xl font-bold mb-6">
              WELCOME TO INFINITRA
            </h1>
            <p className="text-xl md:text-2xl mb-8 max-w-4xl mx-auto leading-relaxed">
              Democratizing technology for Everyone to Build the Future, Faster!
            </p>
            <p className="text-lg mb-12 text-gray-300 max-w-3xl mx-auto">
              We simplify complex technology so you can innovate, launch, and scale in weeks — not years.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-lg text-lg font-semibold transition-colors">
                Get Your Free Strategy Session
              </button>
              <button className="bg-transparent border-2 border-blue-400 text-blue-400 hover:bg-blue-400 hover:text-white px-8 py-4 rounded-lg text-lg font-semibold transition-colors">
                ✨ Try Our AI Assistant
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">
              30+ years of customer-obsession.
            </h2>
            <p className="text-xl text-gray-600">Cloud-native. AI-driven. Real impact, zero fluff.</p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
            <div className="p-6">
              <div className="text-4xl font-bold text-blue-600 mb-2">40%</div>
              <p className="text-gray-700">Reduce infrastructure costs through smart migration and modernization</p>
            </div>
            <div className="p-6">
              <div className="text-4xl font-bold text-blue-600 mb-2">3x</div>
              <p className="text-gray-700">Improve model deployment velocity using integrated AI/ML pipelines</p>
            </div>
            <div className="p-6">
              <div className="text-4xl font-bold text-blue-600 mb-2">Petabyte-scale</div>
              <p className="text-gray-700">Achieve real-time insights across datasets using AWS analytics stack</p>
            </div>
          </div>
        </div>
      </section>

      {/* Solutions Section */}
      <section id="what-we-do" className="py-16 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">SOLUTIONS</h2>
            <p className="text-xl text-gray-600">Enterprise Solutions for Digital Transformation</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div className="bg-white p-8 rounded-lg shadow-lg">
              <div className="text-blue-600 text-sm font-semibold mb-2">01</div>
              <h3 className="text-xl font-bold mb-4">Greenfield AI and Cloud Strategy</h3>
              <p className="text-gray-600 mb-4">
                Build your AI and cloud presence from the ground up with our comprehensive strategy and implementation services.
              </p>
              <div className="flex flex-wrap gap-2">
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">Strategic Planning</span>
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">Cost Optimization</span>
              </div>
            </div>

            <div className="bg-white p-8 rounded-lg shadow-lg">
              <div className="text-blue-600 text-sm font-semibold mb-2">02</div>
              <h3 className="text-xl font-bold mb-4">Industry Solutions using Generative AI</h3>
              <p className="text-gray-600 mb-4">
                Our Generative AI Product Suite offers modular, ready-to-deploy solutions designed to solve industry-specific challenges.
              </p>
              <div className="flex flex-wrap gap-2">
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">Custom AI Models</span>
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">Rapid Deployment</span>
              </div>
            </div>

            <div className="bg-white p-8 rounded-lg shadow-lg">
              <div className="text-blue-600 text-sm font-semibold mb-2">03</div>
              <h3 className="text-xl font-bold mb-4">Migrate & Modernize on AWS</h3>
              <p className="text-gray-600 mb-4">
                Seamlessly migrate and modernize your applications to AWS Cloud with our specialized expertise.
              </p>
              <div className="flex flex-wrap gap-2">
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">Zero Downtime</span>
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">Performance Boost</span>
              </div>
            </div>

            <div className="bg-white p-8 rounded-lg shadow-lg">
              <div className="text-blue-600 text-sm font-semibold mb-2">04</div>
              <h3 className="text-xl font-bold mb-4">NextGen Managed Services</h3>
              <p className="text-gray-600 mb-4">
                Our NextGen MSP platform delivers intelligent automation for all managed service activities.
              </p>
              <div className="flex flex-wrap gap-2">
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">24/7 Monitoring</span>
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm">Automated Scaling</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Contact Section */}
      <section id="contact" className="py-16 bg-gray-900 text-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl font-bold mb-8">Ready to transform your business?</h2>
          <p className="text-xl mb-8 text-gray-300">
            Get in touch with our team of experts and start your digital transformation journey today.
          </p>
          <div className="flex flex-col sm:flex-row gap-8 justify-center items-center">
            <div>
              <h3 className="font-semibold mb-2">Get In Touch</h3>
              <p className="text-blue-400">help@theinfinitra.com</p>
              <p className="text-gray-400 text-sm">24hr response</p>
            </div>
            <div>
              <h3 className="font-semibold mb-2">Visit Us</h3>
              <p>🇮🇳 Hyderabad, Asia Pacific</p>
              <p>🇺🇸 Seattle, North America</p>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-800 text-gray-400 py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <p>© 2025 Copyright Infinitra Innovations LLP</p>
        </div>
      </footer>
    </div>
  );
};

export default Home;