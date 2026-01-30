import uvicorn
from service import LogicService
from models import ModelLoader
import matplotlib.pyplot as plt
import networkx as nx

def local_run():
    # Final manual test script
    loader = ModelLoader()
    service = LogicService(loader)
    
    test_policy = [
        "Employees must wear badges at all times.",
        "Contractors are not employees.",
        "Badges are only issued to permanent staff."
    ]
    
    print("🚀 Building Graph...")
    service.build_logic_graph(test_policy)
    
    print("🧪 Running Adversarial Attack on Rule 1...")
    loopholes = service.run_adversarial_test(test_policy[0])
    print(f"Adversarial Loopholes: {loopholes}")

    # Visualization
    pos = nx.spring_layout(service.G)
    nx.draw(service.G, pos, with_labels=True, node_color='orange')
    plt.show()

if __name__ == "__main__":
    # Uncomment for API: uvicorn.run(app, host="0.0.0.0", port=8000)
    local_run()