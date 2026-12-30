--  Occupation will only contain one of the following values: Doctor, Professor, Singer or Actor.

-- Sample Input

-- An OCCUPATIONS table that contains the following records:



-- Sample Output

-- Ashely(P)
-- Christeen(P)
-- Jane(A)
-- Jenny(D)
-- Julia(A)
-- Ketty(P)
-- Maria(A)
-- Meera(S)
-- Priya(S)
-- Samantha(D)
-- There are a total of 2 doctors.
-- There are a total of 2 singers.
-- There are a total of 3 actors.
-- There are a total of 3 p


SELECT 
CONCAT(NAME ,'(',LEFT(OCCUPATION,1),')')
FROM OCCUPATIONS
ORDER BY NAME ;

SELECT CONCAT('There are a total of ', count(OCCUPATION),' ',LOWER(OCCUPATION),'s.') AS Result
FROM OCCUPATIONS
GROUP BY OCCUPATION 
ORDER BY COUNT(OCCUPATION) , LOWER(OCCUPATION) ;