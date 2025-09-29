from pyscript import when, display, document

@when("click", "#submit-btn")
def show_message(event):
    name = document.querySelector("#name").value
    age = document.querySelector("#age").value
    school = document.querySelector("#school").value
    hobbies = document.querySelector("#hobbies").value
    pronouns = document.querySelector("#pronouns").value
    motto = document.querySelector("#motto").value

    # Clear the output div first
    document.querySelector("#output").innerText = ""

    # ✅ Check if any field is blank
if not name or not age or not school or not hobbies or not pronouns or not motto:
    display("please input data", target="output")
else:
    # Multiline message using input values
    message = f"""👤 Student Profile
    Name   : {name}
    Age    : {age}
    School : {school}
    Hobbies or Interests: {hobbies}
    Pronouns (she/he/they): {pronouns}
    Motto: {motto}

    ✏️ Notes:
    {name} is currently {age} years old and studies at {school}. {pronouns} like(s) {hobbies}. {pronouns} believe(s) in the motto, "{motto}."
    This information was gathered through input fields and displayed using
    a multiline string in Python via PyScript.
    """

    display(message, target="output")


