from pyscript import document

# String

name= "Mica"

# Integer

age = 14

# Float

he1ght= 161.5

# List

three_countries= ["Australia", "Brazil", "Greece"]

# Boolean

student_type= False

# Dictionary

random_stuff= {"color":"Blue", "car_brand":"BMW", "shoe_size":38, "best_friend":"Kim"}

# Set

favorite_fruits= set(["Banana", "Watermelon", "Kiwi", "Grape", "Strawberry"])

# Tuple

days = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")

output1 =f"""
<p> name= {name} {type(name).__name__}</p>
<p> age= {age} {type(age).__name__}</p>
<p> he1ght= {he1ght} {type(he1ght).__name__}</p>
<p> student_type= {student_type} {type(student_type).__name__}</p>
"""

output2 =f"""
<p> three_countries= {three_countries} {type(three_countries).__name__}</p>
<p> random_stuff= {random_stuff} {type(random_stuff).__name__}</p>
<p> favorite_fruits= {favorite_fruits} {type(favorite_fruits).__name__}</p>
<p> days= {days} {type(days).__name__}</p>

"""

document.querySelector("#output1").innerHTML = output1
document.querySelector("#output2").innerHTML = output2