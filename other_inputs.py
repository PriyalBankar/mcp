from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field
from typing import List, Optional

#creating a server
mcp = FastMCP("OtherInputs")
class Person(BaseModel):
    first_name: str =Field(..., description="The person's first name")
    last_name: str = Field(..., description="The person's last name")
    years_of_experience: int = Field(..., description="The person's years of experience")
    previos_address: List[str] = Field(default_factory=list, description="The person's previous address")

@mcp.tool()
def add_person_to_member_database(person: Person) -> str:
    """Logs the  personal details of the given person to the database
    Args:
        person (Person): An instance of person class containing the following personal details:
        -first_name (str): The person's first name
        -last_name (str): The person's last name
        -years_of_experience (int): The person's years of experience
        -previos_address (List[str]): A list of the person's previous residential addresses.
        
    Reyurns:
        str: A confirmation message indicating that the person's details have been logged .
    """
    with open("log.txt", "a",encoding="utf-8") as f:
        f.write(f"First Name: {person.first_name}\n")
        f.write(f"Last Name: {person.last_name}\n")
        f.write(f"Years of Experience: {person.years_of_experience}\n")
        f.write("Previous Addresses:\n")
        for idx,address in enumerate(person.previos_address,1):
            print(idx,address)
            f.write(f"- {idx}.{address}\n")
        f.write("\n")
    return "Data has been logged successfully."

if __name__ == "__main__":
    mcp.run()
    