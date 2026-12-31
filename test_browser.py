def test_form(page):
    page.goto("https://play2.automationcamp.ir/")
    #First Name
    page.locator("#fname").fill("Arash")
    #Last Name
    page.locator("#lname").fill("Rahimi")
    #Radio Button
    page.locator("#male").check()
