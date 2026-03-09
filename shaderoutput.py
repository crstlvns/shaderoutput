import hou, sys, nodesearch, operator

def find_output(output_names, node):
    candidate_nodes = None
    for name in output_names:
        matcher = nodesearch.NodeType(name, typecat=None, exact=True)
        candidate_nodes = matcher.nodes(node.parent())
        if len(candidate_nodes) > 0:
            break
            
    if len(candidate_nodes) == 0:
        print("No output node found")
        print(output_names)
        return False
        
    output_node = None
    if len(candidate_nodes) == 1:
        output_node = candidate_nodes[0]
        if node == output_node:
            print("No recursive connection allowed")
            return False
    else:
        # calc distance for each node
        candidate_nodes_dist = {}
        for candidate in candidate_nodes:
            distance = (candidate.position() - node.position()).lengthSquared()
            candidate_nodes_dist[candidate] = distance
            
        nodes_sorted = sorted(candidate_nodes_dist.items(), key = lambda kv: kv[1])
        
        for candidate, distance in nodes_sorted:
            if candidate.position().x() > node.position().x():
                node_output = candidate
                break
        if node_output == None:
            node_output = nodes_sorted[0][0]
        
    return output_node
    
def connect_redshift(node):
    output_node = find_output(["redshift_material", "redshift_usd_material"], node)
    output_node.setInput(0, node)

def connect_arnold(node):
    output_node = find_output(["arnold_material"], node)
    output_node.setInput(0, node)
    
def connect_octane(node):
    output_node = find_output(["octane_material"], node)
    output_node.setInput(0, node)
    
def connect_karma(node):
    output_node = find_output(["suboutput"], node)
    if node.outputDataTypes()[0] == "surface":
        output_node.setInput(0, node)
    else:
        matcher = nodesearch.NodeType("mtlxsurface_unlit",typecat=None, exact=True)
        candidate_nodes = matcher.nodes(node.parent())
        unlit_shader = None
        if len(candidate_nodes) > 0:
            for candidate in candidate_nodes:
                if candidate.name() == "texpreview":
                    unlit_shader = candidate
        if not unlit_shader:
            unlit_shader = output_node.createInputNode(0, "mtlxsurface_unlit", node_name="texpreview")
            pos = output_node.position()
            pos[1] += 2
            unlit_shader.setPosition(pos)
            unlit_shader.setColor(hou.Color(0.45, 0.37, 0.8))
        else:
           output_node.setInput(0, unlit_shader)
        unlit_shader.setInput(1, node)
    
def connect():
    nodes = hou.selectedNodes()
    if len(nodes) == 0:
        return False
    node = nodes[0]
    renderer = node.type().name().split("::")[0]

    if renderer == "redshift":
        connect_redshift(node)
    elif renderer == "arnold":
        connect_arnold(node)
    elif renderer == "octane":
        connect_octane(node)
    elif (node.type().name()[:4] == "mtlx" or node.type().name()[:3] == "kma"):
        connect_karma(node)
    else:
        print("Unknown renderer")