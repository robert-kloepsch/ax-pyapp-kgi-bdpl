USE [dbApparo_DEV_Data]
GO

/****** Object:  View [dbo].[BPT_PLANNABLES_V]    Script Date: 5/9/2023 4:28:32 PM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

ALTER VIEW [dbo].[BPT_PLANNABLES_V]
AS
SELECT        
	KRG, 
	[Name], 
	Debitor, 
	Startdatum, 
	Enddatum, 
	[Current_Price_Start_Date],
    [Current_Price_End_Date],
	[Customer Price Group],
	[Item No_], 
	P_D365,
	JAN, 
	FEB, 
	MAR, 
	APR, 
	MAY, 
	JUN, 
	JUL, 
	AUG, 
	SEP, 
	OCT, 
	NOV, 
	DEC
FROM [BPT_EXCELDEBITORS] 
--Removes Prices and Articles from debitors that have been closed
WHERE YEAR([Current_Price_End_Date]) >=  (SELECT [Year] FROM [BPT_BUD_TEMPLATE_PM]) 
AND [Current_Price_End_Date] IS NOT NULL

GO