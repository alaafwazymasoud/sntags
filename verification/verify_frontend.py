from playwright.sync_api import sync_playwright
import os

def verify_restaurant_menu():
    # Use absolute path for file URL
    file_path = os.path.abspath('index.html')
    url = f'file://{file_path}'

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Go to the page
        print(f"Navigating to {url}")
        page.goto(url)

        # Check if the Restaurant Menu section exists
        print("Checking for Restaurant Menu section...")
        section = page.locator('#restaurant-menu')
        if section.count() > 0:
            print("Section found!")

            # Scroll to the section
            section.scroll_into_view_if_needed()

            # Take a screenshot of the section
            screenshot_path = 'verification/restaurant_menu.png'
            page.screenshot(path=screenshot_path, full_page=False) # Taking viewport screenshot after scroll
            # Better: screenshot just the section + some context, or the whole page
            # Let's take a screenshot of the viewport
            page.screenshot(path=screenshot_path)
            print(f"Screenshot saved to {screenshot_path}")
        else:
            print("Error: #restaurant-menu section not found.")

        browser.close()

if __name__ == "__main__":
    verify_restaurant_menu()
