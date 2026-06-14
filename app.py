"""
OS Simulator - Main Application Entry Point
"""
from flask import Flask
from config import *
from routes.home_routes import home_bp
from routes.cpu_routes import cpu_bp
from routes.memory_routes import memory_bp
from routes.vm_routes import vm_bp
from routes.disk_routes import disk_bp

# Create Flask application
app = Flask(__name__)
app.config.from_object('config')

# Register blueprints
app.register_blueprint(home_bp)
app.register_blueprint(cpu_bp)
app.register_blueprint(memory_bp)
app.register_blueprint(vm_bp)
app.register_blueprint(disk_bp)

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return {'error': 'Page not found'}, 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return {'error': 'Internal server error'}, 500

if __name__ == '__main__':
    print(f"Starting {app.config['APP_NAME']} v{app.config['APP_VERSION']}")
    print("Running on http://localhost:5000")
    app.run(debug=app.config['DEBUG'], host='0.0.0.0', port=5000)
