-- Query the list of CITY names from STATION that either do not start with vowels or do not end with vowels. 
-- Your result cannot contain duplicates.

SELECT DISTINCT city 
FROM station 
WHERE 
  -- Changed AND to OR so cities qualify if they fail EITHER the start check OR the end check
  LEFT(LOWER(TRIM(city)), 1) NOT IN ('a', 'e', 'i', 'o', 'u')
  OR 
  RIGHT(LOWER(TRIM(city)), 1) NOT IN ('a', 'e', 'i', 'o', 'u');
