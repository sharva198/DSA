// Retail Mart graph schema, sample nodes, and relationships (Neo4j)
CREATE CONSTRAINT customer_id_unique IF NOT EXISTS
FOR (c:Customer) REQUIRE c.id IS UNIQUE;

CREATE CONSTRAINT product_sku_unique IF NOT EXISTS
FOR (p:Product) REQUIRE p.sku IS UNIQUE;

CREATE (c1:Customer {id: 'C101', name: 'Neha', city: 'Pune'})
CREATE (c2:Customer {id: 'C102', name: 'Vikram', city: 'Mumbai'})
CREATE (p1:Product {sku: 'P01', name: 'Mechanical Keyboard', category: 'Electronics', price: 4500})
CREATE (p2:Product {sku: 'P02', name: 'Coffee Grinder', category: 'Kitchen', price: 2200})
CREATE (cat1:Category {name: 'Electronics'})
CREATE (cat2:Category {name: 'Kitchen'})

MERGE (p1)-[:IN_CATEGORY]->(cat1)
MERGE (p2)-[:IN_CATEGORY]->(cat2)
MERGE (c1)-[:PURCHASED {quantity: 1, channel: 'Online'}]->(p1)
MERGE (c2)-[:PURCHASED {quantity: 2, channel: 'Store'}]->(p2);

MATCH (c:Customer)-[r:PURCHASED]->(p:Product)-[:IN_CATEGORY]->(cat:Category)
RETURN c.name AS customer, p.name AS product, cat.name AS category, r.quantity AS qty;
