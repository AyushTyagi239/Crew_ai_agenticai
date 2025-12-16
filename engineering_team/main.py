#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime

from engineering_team.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

requirements = """
A simple software marketplace system for selling Ayush Tyagi’s self-made software projects.

The system should display a catalog of software projects created by Ayush Tyagi, each with a name,
description, category (AI, Game, Web), and price.

The system should allow a user to:
- View all available projects
- View details of a single project
- Add projects to a cart
- Remove projects from the cart
- View cart contents and total price
- Checkout and place an order

The system should store a list of completed orders with purchased projects.

The system should prevent:
- Adding the same project multiple times to the cart
- Checkout with an empty cart

The system should also expose static profile information about Ayush Tyagi on the frontend, including:
- Professional summary
- Education
- Certifications

The system is a prototype/demo and assumes a single user.
All logic should be implemented in Python without external payment integration.
"""

module_name = "accounts.py"
class_name = "Account"


def run():
    """
    Run the research crew.
    """
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }

    # Create and run the crew
    result = EngineeringTeam().crew().kickoff(inputs=inputs)


if __name__ == "__main__":
    run()