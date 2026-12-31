-- Write a query to find the node type of Binary Tree ordered by the value of the node. Output one of the following for each node:

-- Root: If node is root node.
-- Leaf: If node is leaf node.
-- Inner: If node is neither root nor leaf node.

select 
N  ,
case
    when P is null then 'Root' 
    when N not in (select P from BST where P IS NOT NULL) THEN 'Leaf'
    else 'Inner'
end as nodetype
from BST
order by N  ;
