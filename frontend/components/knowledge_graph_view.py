import streamlit as st
import streamlit.components.v1 as components
import json

def render_knowledge_graph(graph_data):
    """
    Renders an interactive network graph using Vis.js embedded in an iframe.
    Colors and structures change based on nodes and edges provided by the mock database.
    """
    if not graph_data:
        st.warning("No graph data available to render.")
        return

    st.markdown("<h3 style='font-size: 1.1rem; color: #0A1931; font-weight: 700; margin-bottom: 5px;'>🎓 Interactive Knowledge Relationship Graph</h3>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 0.85rem; color: #718096; margin-top: 0; margin-bottom: 15px;'>Drag nodes to explore links. Zoom in/out to see hierarchy rules.</p>", unsafe_allow_html=True)

    # Format nodes for Vis.js
    vis_nodes = []
    
    # Assign styling classes or custom colors based on levels
    for idx, node_name in enumerate(graph_data["nodes"]):
        # Root node styling (e.g. University Handbook or major department heading)
        if idx == 0:
            color_config = {
                "background": "#0A1931",
                "border": "#C9A84C",
                "highlight": {"background": "#C9A84C", "border": "#0A1931"},
                "hover": {"background": "#15305B", "border": "#C9A84C"}
            }
            font_config = {"color": "#C9A84C", "size": 16, "bold": True}
            size = 30
        else:
            color_config = {
                "background": "#FFFFFF",
                "border": "#0A1931",
                "highlight": {"background": "#FEF3C7", "border": "#C9A84C"},
                "hover": {"background": "#F7FAFC", "border": "#0A1931"}
            }
            font_config = {"color": "#2D3748", "size": 13}
            size = 20
            
        vis_nodes.append({
            "id": node_name,
            "label": node_name,
            "color": color_config,
            "font": font_config,
            "size": size,
            "shape": "dot"
        })

    # Format edges for Vis.js
    vis_edges = []
    for edge in graph_data["edges"]:
        vis_edges.append({
            "from": edge[0],
            "to": edge[1],
            "color": {"color": "#A0AEC0", "highlight": "#C9A84C"}
        })

    # Vis.js configuration as JSON strings to inject into template
    nodes_json = json.dumps(vis_nodes)
    edges_json = json.dumps(vis_edges)

    # Vis.js embedded HTML
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
        <style type="text/css">
            #mynetwork {{
                width: 100%;
                height: 380px;
                border: 1px solid #E2E8F0;
                border-radius: 12px;
                background-color: #FAFAFB;
            }}
            body {{
                margin: 0;
                padding: 0;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                overflow: hidden;
            }}
        </style>
    </head>
    <body>
        <div id="mynetwork"></div>
        <script type="text/javascript">
            // Create raw datasets
            var nodes = new vis.DataSet({nodes_json});
            var edges = new vis.DataSet({edges_json});

            // Create container
            var container = document.getElementById('mynetwork');

            // Wire data
            var data = {{
                nodes: nodes,
                edges: edges
            }};

            // Setup styling options
            var options = {{
                nodes: {{
                    borderWidth: 2,
                    shadow: {{
                        enabled: true,
                        color: 'rgba(0,0,0,0.05)',
                        size: 3,
                        x: 1,
                        y: 1
                    }}
                }},
                edges: {{
                    width: 2,
                    arrows: {{
                        to: {{ enabled: true, scaleFactor: 0.5 }}
                    }},
                    smooth: {{
                        type: 'cubicBezier',
                        forceDirection: 'vertical',
                        roundness: 0.4
                    }}
                }},
                interaction: {{
                    hover: true,
                    zoomView: true,
                    dragView: true
                }},
                physics: {{
                    enabled: true,
                    barnesHut: {{
                        gravitationalConstant: -2000,
                        centralGravity: 0.3,
                        springLength: 95,
                        springConstant: 0.04,
                        damping: 0.09,
                        avoidOverlap: 0.5
                    }}
                }}
            }};

            // Draw network
            var network = new vis.Network(container, data, options);
        </script>
    </body>
    </html>
    """
    
    # Render vis.js HTML block
    components.html(html_code, height=400, scrolling=False)
