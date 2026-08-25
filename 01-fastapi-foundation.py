from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title="Order Service",
    description=(
        "Internal API for managing orders"
        "Handle creation, tracking of delivery systems"
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

@app.get("/")
def read_root():
    """Root endpoint - Health check"""
    #  FastAPI converts this dict into JSON
    return {"message": "Welcome to swiggy Order Service",
            "status": "healthy"}

@app.get("/about")
def about():
    """Returns API metadata"""
    return{
        "service": "order-service",
        "team": "ap-south-01",
        "version": "1.2.2"
    }
#oreders page. For every order 
@app.get("/orders")
def list_orders():
    """List recent orders"""
    return{
        "orders": [
            {"id": 1, "item": "first", "status":"delivered"},
             {"id": 2, "item": "second", "status":"preparing"},
              {"id": 3, "item": "third", "status":"delivered"}
        ]
    }
#This is the order status page to give info tothe admin
# Tehe request immediately mean
@app.get("/orders/status")
def order_status():
    """Get Order Status"""
    return{
        "total_today":2_3_4_5,
        "top_city": "abc"


    }

# debug information generation
@app.get("/debug/request/info")
async def request_infor(request: Request):
    """Inspect the raw request object"""
    return {
        "method":request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
        "path_params": request.path_params,
        "query_params": dict(request.query_params)
    }

@app.get(
    "/orders/active",
    summary="Get Active Orders",
    description=(
        "Return all orders tat are currently being prepared"
        "or out of delivery"
    ),
    tags=["orders"],
    response_description="List of active order objects",
    deprecated=False,
)
def get_active_order():
    """This docstring also appears in docs """
    return{
        "active_orders": [
                    {"id": 1, "item": "first", "status":"delivered"},
                     {"id": 2, "item": "second", "status":"preparing"},
                      {"id": 3, "item": "third", "status":"delivered"}
                ]

    }
 
@app.get("/restaurants", tags=["Restaurants"])
def list_restro():
    """Another docstring for another endpoint"""
    return{
        "restaurants": [
            {"test": "test"}
        ]
    }




# lifecycle of fastapi
# client request > uvicorn ASGI server > starlett route matching> middleware (cors, auth, logging)>Dependency injection resolves (DB, auth)> pydantic validation (request data)> custom function(like orders)>pydentic validation (response)
#> middleware (response side) > uvicorn sends http response back