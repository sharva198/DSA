// Graph traversal and shortest-path queries for Neo4j / Aura
MATCH (c:Customer {id: 'C101'})-[:PURCHASED]->(p:Product)<-[:PURCHASED]-(other:Customer)
WHERE other.id <> c.id
RETURN other.name AS peer_customer,
       collect(DISTINCT p.name) AS shared_products,
       count(DISTINCT p) AS overlap_count
ORDER BY overlap_count DESC, peer_customer ASC;

// Degree count per customer
MATCH (c:Customer)
OPTIONAL MATCH (c)-[r:PURCHASED]->()
RETURN c.name AS customer, count(r) AS purchase_edges
ORDER BY purchase_edges DESC, customer ASC;

// Shortest path between two nodes (when connected)
MATCH p = shortestPath((a:Customer {id: 'C101'})-[*..4]-(b:Customer {id: 'C102'}))
RETURN [n IN nodes(p) | coalesce(n.name, n.sku, n.id)] AS path_nodes,
       length(p) AS hops;
