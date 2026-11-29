CREATE DATABASE bank_loan_analytics;

USE bank_loan_analytics;
# creating the tables
create table loans(
id bigint primary key,
loan_amount decimal(12,2),
funded_amount decimal(12,2),
term varchar(20),
intrest_rate decimal(6,3),
installement decimal(12,2),

annual_income decimal(14,2),
emp_lenght varchar(30),
home_ownership varchar(30),
verification_status varchar(30),
address_state char(2),

grade char(1),
sub_grade varchar(2),
ddti decimal(8,3),
fico_range_low smallint,
fico_range_high smallint,
delinq_2yrs int,

loan_status varchar(100),
out_prncp decimal(14,2),
total_pymnt decimal(14,2),
total_rec_prncp decimal(14,2),
total_rec_int decimal(14,2),
recoveries decimal(14,2),

purpose varchar(50),
issue_d varchar(10),
last_paymnt_d varchar(10));
# showing the tables
show tables;
SELECT COUNT(*) AS existing_records from loans;

USE bank_loan_analytics;

SELECT COUNT(*) AS total_loans FROM loans;
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT id) AS unique_loan_ids,
    COUNT(*) - COUNT(DISTINCT id) AS duplicate_ids
FROM loans;

select loan_status,
count(*) as total_loans,
round(
count(*)*100.0/(select count(*) from loans),2) as percentage
from loans 
group by loan_status
order by total_loans desc;

# missing value analysis

select 
count(*) as total_records,
sum(annual_income is null)as missing_annaul_income,
sum(intrest_rate is null)as missing_intrest_rate,

sum(loan_amount is null) as missing_loan_amount,
sum(grade is null) as missing_grade,
sum(loan_status is null)as missing_loan_status,
sum(ddti is null) as missing_dti from loans;

# loan amount analysis
select
count(*) as total_loans,
round(sum(loan_amount),2) as total_loan_amount,
round(avg(loan_amount),2) as average_loan_amount,

min(loan_amount) as minimum_loan_amount, 
max(loan_amount) as maximum_loan_amount
from loans;

# credit grade analysis
select 
grade,
count(*) as total_loans,
round(avg(loan_amount),2) as average_loan_amount,
round(avg(intrest_rate),2) as average_loan_intrest_rate
from loans
group by grade
order by grade;

# loan status by credit grade

select 
grade,
loan_status,
count(*) as total_loans
from loans
group by grade ,loan_status
order by grade , total_loans desc;

# claculate the charged-off rate by grade
select 
grade,
count(*) as resolved_loans,

sum(case when loan_status = 'fully paid' then 1 else 0 end) as fully_paid_loans,

sum(case when loan_status = 'charged off 'then 1 else 0 end) as charged_off_loans,

round(sum(loan_status = 'charged off')*100.0/count(*),
2) as charged_off_rate
from loans
where loan_status in ('fully paid','charged off')
group by grade
order by grade;

# verfying the actual charged-off records
select
loan_status,
count(*) as total_loans
from loans
where loan_status like '%charged%'
group by loan_status;

# fixing the grade-wise charged-off analysis

select
grade,
count(*) as resolved_loans,

sum(loan_status like '%Fully paid%') as fully_paid_loans,
sum(loan_status like '%charged off%') as charged_off_loans,

round(sum(loan_status like '%charged off%')*100.0 / count(*),2) as charged_off_rate

from loans

where loan_status like '%Fully paid%' or loan_status like '%charged off%'

group by grade
order by grade;

# loan purpose analysis

select
purpose,
count(*) as total_loans,
round(avg(loan_amount),2) as average_loan_amount,
round(avg(intrest_rate),2)as average_intrest_rate
from loans
group by purpose
order by total_loans desc;

# credit risk by loan purpose

select
purpose,
count(*) as resolved_loans,

sum(loan_status like '%fully paid%') as fully_paif_loans,
sum(loan_status like '%charged off%') as charged_off_loans,

round(sum(loan_status like '%charged off%')*100.0/count(*),2) as charged_off_rate

from loans

where loan_status like '%fully paid%' or loan_status like '%charged off%'

group by purpose

order by charged_off_rate desc;

# state wise loan analysis

select
address_state,
count(*) as total_loans,
round(sum(loan_amount),2) as total_loan_amout,
round(avg(loan_amount),2) as average_loan_amount
from loans
group by address_state
order by total_loans desc
limit 15;

# state wise credit risk analysis

select
address_state,
count(*) as resolved_loans,
sum(loan_status like '%fully paid%') as fully_paid_loans,
sum(loan_status like '%charged off%') as charged_off_loans,

round(sum(loan_status like'%charged off%')*100.0/count(*),2 )as charged_off_rate

from loans
where loan_status like '%fully paid%' or loan_status like '%charged off%'

group by address_state

order by charged_off_rate desc
limit 15;

# loan term analysis

select 
term,
 count(*) as resolved_loans,
 sum(case when trim(loan_status) ='fully paind' then 1 else 0 end) as fully_paid_loans,
 sum(case when trim(loan_status) = 'charged off'then 1 else 0 end) as charged_off_loans,
 
 round(sum(case when trim(loan_status)= 'charged off'then 1 else 0 end)*100.0/count(*),2) as charged_off_rate
 
 from loans
 
 where loan_status in ('fully paid' , 'charged off')
 group by term
 order by term;
 --
 select distinct loan_status
 from loans
 where loan_status like '%fully%';

select loan_status,
count(*) as total_loans
from loans
where loan_status ='fully paid'
group by loan_status;

# testing the case expression independently

use bank_loan_analytics;

show columns from loans;

select term 
from bank_loan_analytics.loans
limit 10;

USE bank_loan_analytics;

SELECT
    term,
    count(*) AS fully_paid_loans
from loans
where loan_status = 'fully paid'
group by term
order by term;


# comparing repqyment performance

select
term,
count(*) as total_loans,
sum( case when loan_status = 'fully paid' then 1 else 0 end)as fully_paid_loans,

sum(case when loan_status = 'charged off' then 1 else 0 end)as charged_off_loans,

round(sum(case when loan_status = 'fully paid' then 1 else 0 end)*100.0/count(*),2 )as fully_paid_percentage

from loans
group by term
order by term;

# credit grade analysis(a-g)

select grade,
count(*) as total_loans,
sum(case when loan_status = 'fully paid' then 1 else 0 end) as fully_paid_loans,

sum(case when loan_status = 'charged off' then 1 else 0 end) as charged_off_loans,

 round(sum(case when loan_status = 'charged off' then 1 else 0 end)*100.0/count(*),2)as charged_off_percentage
 from loans
 group by grade
order by grade; 
--
select
address_state,
count(*) as total_loans,
round(sum(loan_amount),2) as total_loan_amout,
round(avg(loan_amount),2) as average_loan_amount
from loans
group by address_state
order by total_loans desc
limit 10;
--
# intrest rate analysis
select grade,
count(*) as total_loans,
round(avg(intrest_rate),2) as average_intrest_rate,
round(min(intrest_rate),2) as minimum_intrest_rate,
round(max(intrest_rate),2) as maximum_intrest_rate
from  loans
group by grade
order by grade;

# annual income vs loan amount

select case
when annual_income < 30000 then 'Below 30k'
when annual_income < 60000 then '30k - 60k'
when annual_income < 100000 then '100k-150k'
else 'above 150k'
end as income_group,

count(*) as total_loans,
round(avg(annual_income),2) as average_income,
round(avg(loan_amount),2) as average_loan_amount
from loans
where annual_income is not null
group by income_group
order by min(annual_income);

# home ownership analysis

select home_ownership,
count(*) as total_loans,
round(avg(loan_amount),2) as average_loan_amount,
sum(case when loan_status='charged off' then 1 else 0 end) as charged_0ff_loans,
round(sum(case when loan_status='charged off' then 1 else 0 end) * 100.0/count(*),2)as charged_off_percentage
from loans
group by home_ownership
order by total_loans desc;

# employment length analysis

select emp_lenght,
count(*) as total_loans,
round(avg(annual_income),2) as average_income,
round(sum(case when loan_status = 'charged_off' then 1 else 0 end)*100.0/count(*),2)as charged_off_percentage
from loans
group by emp_lenght
order by total_loans desc;
--
select
emp_lenght,
count(*) as total_loans,
round(avg(annual_income),2)as average_income,sum(case when loan_status = 'charged off' then 1 else 0 end)as charged_off_loans,
round(sum(case when loan_status = 'charged off'then 1 else 0 end)*100.0/count(*),2)as charged_off_percentage
from loans
group by emp_lenght
order by total_loans desc;

# final main analysis
select count(*) as total_loans,
round(sum(loan_amount),2)as total_amount,
round(avg(loan_amount),2)as average_amount,
round(avg(intrest_rate),2)as average_intrest_rate,

sum(case when loan_status = 'fully paid' then 1 else 0 end)as fully_paid_loans,
sum(case when loan_status = 'charged off' then 1 else 0 end) as charged_off_loans,

round(sum(case when loan_status = 'charged off' then 1 else 0 end)*100.0/count(*),2)as charged_off_percentage
from loans;


