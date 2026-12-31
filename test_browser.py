def test_form(page):
    page.goto("https://play2.automationcamp.ir/")
    #First Name
    first_name = page.locator("#fname")
    first_name.fill("Arash")
    assert first_name.input_value() == "Arash"
    #Last Name
    last_name = page.locator("#lname")
    last_name.fill("Rahimi")
    assert last_name.input_value() == "Rahimi"
    #Radio Button
    male = page.locator("#male")
    male.check()
    assert male.is_checked()
    #Dropdown
    dropdown = page.locator("#options")
    dropdown.select_option("option 3")
    assert dropdown.input_value() == "option 3"
    #Checkbox
    checkbox = page.locator("#option1")
    checkbox.check()
    assert checkbox.is_checked()
    checkbox.uncheck()
    assert not checkbox.is_checked()
    print("passed")