from pydantic import BaseModel



# Automatic Validation : Pydantic checks types automatically:
# Validation Errors
# JSON Conversion: Since FastAPI returns JSON, BaseModel makes serialization easy:

# if it sees BaseModel, FastAPI will automatically:
# Validate request data
# Validate response data
# Generate Swagger/OpenAPI documentation
# Convert Python objects to JSON
# Show field types in /docs

#So MenuItem(BaseModel) is not defining a function. It's defining a data schema/model that FastAPI uses to enforce the structure of menu item data.
class MenuItem(BaseModel):
    id: int
    name: str
    category: str
    price: float
    description: str
    available: bool

# standardize the response output
# give FastAPI a clear contract for what the API response should look like.
# # benefits:
# 1. Response Validation
# 2. Automatic API Documentation: The Swagger UI (/docs) will show exactly what the endpoint returns.
# 3. Consistent Responses: Every endpoint response follows the same structure:
class MenuResponse(BaseModel):
    status: str = "Success"
    count: int
    items: list[MenuItem]

