-- Pivot the Occupation column in OCCUPATIONS so that each Name is sorted alphabetically and displayed underneath its corresponding Occupation. The output should consist of four columns (Doctor, Professor, Singer, and Actor) in that specific order, with their respective names listed alphabetically under each column.

-- Note: Print NULL when there are no more names corresponding to an occupation.

-- Input Format

-- The OCCUPATIONS table is described as follows:

with ctel as (
    select Name , Occupation , ROW_NUMBER() OVER (PARTITION BY  Occupation Order by Name) as  rn
    from occupations
)

select 
MAX(CASE When Occupation = 'Doctor' Then Name END) AS Doctor,
MAX(CASE When Occupation = 'Professor' Then Name END) AS Professor,
MAX(CASE When Occupation = 'Singer' Then Name END) AS Singer,
MAX(CASE When Occupation = 'Actor' Then Name END) AS Actor
from ctel
group by rn 
order by rn;
 