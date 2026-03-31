from playwright.sync_api import sync_playwright, Page
from typing import Generator

class BrowserManager: 
  def __init__(self, headless: bool = False):
    self.headless = headless
    self.playwright = None
    self.browser = None
    self.page = None
  
  def __enter__(self):
    self.playwright = sync_playwright().start()
    self.browser = self.playwright.chromium.launch(
    headless=self.headless,
    args=[
        "--no-sandbox",
        "--disable-setuid-sandbox",
        "--disable-dev-shm-usage",
        "--disable-gpu",
        "--window-size=1920,1080"
    ]
)
    self.context = self.browser.new_context(
      viewport={"width": 1920, "height": 1080},
      user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
    return self

  def __exit__(self, *args):
    if self.browser:
      self.browser.close()
    if self.playwright:
      self.playwright.stop()
  
  def new_page(self) -> Page:
    return self.context.new_page()