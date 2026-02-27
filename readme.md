# Database agent project guide

## Prerequisites

* Python 3.9 or newer installed and on the `PATH`.
* Git 

## Getting the code

Clone the repository or copy the project directory to the new machine:


git clone <https://github.com/mohamedyehiaaa4/database_agent_project.git> Student_db_project
cd Student_db_project

or if you copied the folder manually, `cd` into it.

## Create a virtual environment

It is best to keep project dependencies separate:


python -m venv venv              # create the environment
.\venv\Scripts\activate          # activate it


On the first use you may need to allow the script to run:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

## Install requirements

Install the packages the app needs:

pip install -r requirements.txt


## Configuration files

The app expects two JSON files in the project root:

* `credentials.json` – contains the admin login data.
* `users.json` – contains registered user accounts.

Copy these files from the original machine or create them with the same
format the app uses.  Without them you will not be able to log in.

## Running the app

Start Streamlit from the project directory:

streamlit run app.py


A browser window should open automatically.  If it does not, follow the
link printed in the terminal.


