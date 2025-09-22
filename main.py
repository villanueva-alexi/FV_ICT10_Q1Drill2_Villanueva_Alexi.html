from pyscript import document, display

def gen_message(e):
    name = str(document.getElementById("name").value) # converting input to string
    age = int(document.getElementById("age").value) # converting string input to integer
    school = str(document.getElementById("school").value)

    name = name.title() # capitalizing first letter of each word in name
    school = school.upper() # all uppercase letters for school name

    if age <= 0 or age >= 99:
        document.getElementById("output1").innerHTML = "Invalid age. Please enter a valid number." # quotation marks to indicate single line string value
        return
    # preventing unrealistic ages like negative numbers or very high numbers

    profile = f"""📖 Student\'s Profile\n
    Name \t: {name}
    Age \t: {age}
    School \t: {school}\n
    Notes \t: 
    {name} is {age} years old and studies at {school}.
    This information\'s gathered by using input fields and displayed using a multiline string.
    """ # triple quotes are used for multiline string
        #\t is used for tab space, \n is used for new line and \' is used for single quotation mark---these are escape characters.
        # escape characters are used to represent special characters in a string

    document.getElementById("output1").innerHTML = f"<pre>{profile}</pre>" # Using <pre> to preserve formatting so that escape characters can be shown properly in html.
