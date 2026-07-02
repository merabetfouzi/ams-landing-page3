import json

with open('/Users/mac/.gemini/antigravity/scratch/figma_design.json', 'r') as f:
    data = json.load(f)

def find_node(node, target_id):
    if node.get('id') == target_id: return node
    if 'children' in node:
        for child in node['children']:
            res = find_node(child, target_id)
            if res: return res
    return None

def print_nodes(n, indent=0):
    print("  "*indent + f"- {n.get('name')} ({n.get('id')})")
    for c in n.get('children', []): print_nodes(c, indent+1)

node = find_node(data.get('document', {}), '1:492')
if node: print_nodes(node)
