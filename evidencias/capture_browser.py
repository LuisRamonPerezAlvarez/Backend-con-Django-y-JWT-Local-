import os
import subprocess
from playwright.sync_api import sync_playwright

os.makedirs('evidencias', exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    
    # 1. Frontend Home
    print("Capturing Frontend Home...")
    page.goto('http://localhost:5173')
    page.wait_for_timeout(2000)
    page.screenshot(path='evidencias/01_frontend_home.png')
    
    # 2. Frontend Login
    print("Capturing Frontend Login...")
    page.goto('http://localhost:5173/login')
    page.wait_for_timeout(1500)
    page.screenshot(path='evidencias/02_frontend_login.png')
    
    # 3. Swagger UI
    print("Capturing Swagger UI...")
    page.goto('http://localhost:8000/swagger/')
    page.wait_for_timeout(2500)
    page.screenshot(path='evidencias/03_swagger_ui.png')
    
    browser.close()

print("Browser screenshots captured successfully!")
