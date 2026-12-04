from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

FORM = """
<p>Enter your last name:</p>

<form action="/welcome" method="get">
    <input type="text" name="lname"><br>
    <input type="submit" value="Submit">
</form>
"""

@app.get("/welcome", response_class=HTMLResponse)
def welcome(lname: str = ""):
    if lname == "":
        return FORM
    else:
        return FORM + f"<h2>Welcome, {lname}!</h2>"