import fastapi
import services
import uvicorn



app = fastapi.FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the OminX Neuro-Symbolic AI Policy Loophole Analyzer!"}



@app.post("/analyze_policy")
def analyze_policy(request: services.OminXService.analyze_policy) -> services.OminXService.analyze_policy:
    service = services.OminXService()
    result = service.analyze_policy(request.policy_clauses)
    return result

@app.get("/service_info")
def get_service_info():
    service = services.OminXService()
    return service.get_info()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)