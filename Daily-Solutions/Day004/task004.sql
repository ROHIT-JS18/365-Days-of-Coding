-- Query the list of CITY names from STATION that do not start with vowels. 
-- Your result cannot contain duplicates.

select distinct city from station WHERE
left(city,1) not in ('a','e','o','i','u') ;