from src.graph_compiler import graph
from v4 import chatbot
import sys
import os 
from src.cli import Print
from PIL import Image as PILImage

def visualize(visualization_name:str, force:bool=False):
    try:
        #check if name already exists
        if (not force and os.path.exists(f"visualizations/{visualization_name}.png")):
            print(Print.error(f"{visualization_name} already exists.\nPlease choose a different name."))
            return
        
        with open(f"visualizations/{visualization_name}.png", "wb") as f:
            f.write(chatbot.workflow.get_graph().draw_mermaid_png())
            # f.write(graph.get_graph().draw_mermaid_png())
        PILImage.open(f"visualizations/{visualization_name}.png").show()
        print(Print.success(f"Visualization saved as {visualization_name}.png"))
        
    except Exception as e:
        # This requires some extra dependencies and is optional
        print(e)
        pass

def main():
    # take the first argument from the command line
    visualization_name = "graph"
    force = False
    if len(sys.argv) > 1:
        visualization_name = sys.argv[1]
    if len(sys.argv) > 2:
        force = sys.argv[2]
        if force.lower() == "--force":
            force = True
    visualize(visualization_name,force)

if __name__ == "__main__":
    main()