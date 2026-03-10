import re

from pages.base_page import BasePage

class DashboardPage(BasePage):
  PRODUCTS="(//p[text()='Our Products'])[1]"
  LOGOUT_BTN="(//div[@class='⭐️3hk5qd-0 flex items-center gap-3'])[5]/p"

  def logout(self):
      self.wait_for_element(self.PRODUCTS)
      self.page.get_by_role("img", name="Profile", exact=True).click()
      print("profile clicked")
      self.page.locator("div").filter(has_text=re.compile(r"^Sign Out$")).nth(1).click()
      print("logout clicked")




