from pyscript import document

def average(event):
    average_box = document.getElementById("average")
    result = document.getElementById("result")

    num1_str = document.getElementById("num1").value
    num2_str = document.getElementById("num2").value

    #Checks for no inputted numbers, converts to float.
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)

    except ValueError:
        average_box.innerText = "ERROR: Please enter valid numbers"
        result.innerText = "Input is invalid."
        return

    #Checks for the number range (0-100).
    if not (0 <= num1 <= 100 and 0 <= num2 <= 100):
        average_box.innerText = "ERROR: Please enter numbers between 0-100"
        result.innerText = "Input is invalid."
        return

    #Calculates for the average.
    average = (num1 + num2) / 2
    average_box.innerText = f"Average: {average:.2f}"

    #Conditionals for Pass or Fail.
    if average >= 75 and average <= 100:
        document.getElementById("result").innerText = "You passed! ✅"
        return
    
    if average < 75 and average >= 0:
        document.getElementById("result").innerText = "You failed, try again! ❌"
        return
        