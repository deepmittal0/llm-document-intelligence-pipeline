-- Route extracted fields below a review threshold.
SELECT field,value,CASE WHEN confidence<0.8 THEN 'review' ELSE 'accept' END AS decision
FROM observations
ORDER BY confidence;
