# Half-open block ranges reviewed against Word headings; one variant per source.
# source: question range, guide range, number of multiple-choice questions.
SPECS={
'R1-03':(8,55,58,68,12),'R1-06':(21,76,95,104,16),'R1-08':(5,41,43,53,8),
'R1-09':(5,45,70,92,12),'R1-10':(45,104,137,144,12),'R1-11':(3,52,56,63,12),
'R1-12':(5,51,56,73,16),'R1-13':(2,21,23,25,0),'R1-14':(3,42,47,52,8),
'R1-16':(3,46,47,55,12),'R1-18':(4,51,54,74,8),'R1-19':(2,52,53,73,8),
'R1-20':(2,37,43,53,8),'R1-22':(5,52,55,75,8),'R1-23':(7,51,51,57,12),
'R1-25':(1,23,48,51,0),'R1-27':(2,53,54,55,12),'R1-28':(51,100,107,114,12),
'R1-30':(10,65,80,87,14),'R1-32':(3,39,42,47,8),
'R2-01':(2,49,65,70,12),'R2-02':(2,48,50,56,12),'R2-03':(6,54,73,78,12),
'R2-04':(3,46,55,61,12),'R2-05':(6,75,79,88,25),'R2-06':(5,75,94,107,25),
'R2-07':(3,44,47,58,12),'R2-09':(3,39,45,53,8),'R2-10':(3,43,47,57,12),
'R2-12':(4,46,51,56,8),'R2-13':(1,42,49,55,8),'R2-14':(3,65,90,95,15),
'R2-18':(3,45,57,62,12),'R2-29':(26,76,139,144,12),'R2-20':(4,57,58,66,15),
'R2-21':(2,36,40,47,8),'R2-22':(2,42,92,100,8),'R2-26':(15,64,66,72,12),
'R2-27':(2,55,56,64,12),'R2-28':(5,48,53,62,12),
}
# Explicit exceptions in sources, not guessed solutions.
EXCLUDED={
'R2-19':'Question 2/3 scores disagree with the marking-guide headings.',
'R1-01':'Not selected: source solution has inconsistent signs in graph discussion.',
'R1-02':'Alternative textbook variant substantially overlaps R1-03.',
'R1-04':'Printed question scores sum to 9.5, inconsistent with a 10-point paper.',
'R1-07':'Marking guide factors x²-y²+2x-2y with the wrong sign.',
'R1-15':'Printed question scores sum to 10.5.',
'R1-17':'Question 13 is a table-completion task but the marking table gives an A-D key.',
'R1-21':'No marking guide in the downloaded Word file.',
'R1-24':'Marking headings disagree with paper scores; a factorization is incorrect.',
'R1-26':'Marking guide MC section says 5 points / 0.33 per item, while paper says 3.',
'R2-11':'Two versions of question 17 appear in the same main paper.',
'R2-15':'No marking guide in the downloaded Word file.',
'R2-16':'Several marking-guide subscore headings disagree with row totals.',
'R2-23':'MC section says 3 points but contains 16 questions at 0.25; essay headings also disagree.',
}
