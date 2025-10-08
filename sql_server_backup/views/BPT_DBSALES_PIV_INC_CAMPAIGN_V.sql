USE [dbApparo_DEV_Data]
GO

/****** Object:  View [dbo].[BPT_DBSALES_PIV_INC_CAMPAIGN_V]    Script Date: 5/11/2023 7:24:06 AM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


ALTER VIEW [dbo].[BPT_DBSALES_PIV_INC_CAMPAIGN_V]
AS
SELECT DISTINCT 
                         
	COALESCE(FL.[KRG], camp.[KRG] COLLATE SQL_Latin1_General_CP1_CI_AS, ED.[KRG]) AS KRG,
	COALESCE(FL.[Item_No], camp.[Item_No] COLLATE SQL_Latin1_General_CP1_CI_AS, ED.[Item No_]) AS [Item_No],
	COALESCE(D.[Name], ED.[Name]) AS [Name],
	COALESCE(D.[Debitor], ED.[Debitor]) AS [Debitor],
	COALESCE(D.[Startdatum], ED.[Startdatum]) AS [Startdatum],
	COALESCE(D.[Enddatum], ED.[Enddatum]) AS [Enddatum],
	ED.[Current_Price_Start_Date],
	ED.[Current_Price_End_Date],
	C.[Customer Price Group], 
	CASE WHEN ACT.Total > 0						    THEN 'x' ELSE '' END AS P_ACT, 
    CASE WHEN BUD.Total > 0						    THEN 'x' ELSE '' END AS P_BUD, 
	CASE WHEN LEst.Total > 0 OR camp.T_Total > 0	THEN 'x' ELSE '' END AS P_LEst, 
	CASE WHEN PY.Total > 0						    THEN 'x' ELSE '' END AS P_PY, 
	ED.P_D365,
	ED.P_XLS, 

--- TRADING UNITS ---
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(1,  camp.Item_No, ACT.FC1,  LEst.FC1,  camp.T1)  AS FC1,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(2,  camp.Item_No, ACT.FC2,  LEst.FC2,  camp.T2)  AS FC2,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(3,  camp.Item_No, ACT.FC3,  LEst.FC3,  camp.T3)  AS FC3,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(4,  camp.Item_No, ACT.FC4,  LEst.FC4,  camp.T4)  AS FC4,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(5,  camp.Item_No, ACT.FC5,  LEst.FC5,  camp.T5)  AS FC5,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(6,  camp.Item_No, ACT.FC6,  LEst.FC6,  camp.T6)  AS FC6,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(7,  camp.Item_No, ACT.FC7,  LEst.FC7,  camp.T7)  AS FC7,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(8,  camp.Item_No, ACT.FC8,  LEst.FC8,  camp.T8)  AS FC8,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(9,  camp.Item_No, ACT.FC9,  LEst.FC9,  camp.T9)  AS FC9,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(10, camp.Item_No, ACT.FC10, LEst.FC10, camp.T10) AS FC10,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(11, camp.Item_No, ACT.FC11, LEst.FC11, camp.T11) AS FC11,
	dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(12, camp.Item_No, ACT.FC12, LEst.FC12, camp.T12) AS FC12,

    (dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(1,  camp.Item_No, ACT.FC1,  LEst.FC1,  camp.T1)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(2,  camp.Item_No, ACT.FC2,  LEst.FC2,  camp.T2)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(3,  camp.Item_No, ACT.FC3,  LEst.FC3,  camp.T3)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(4,  camp.Item_No, ACT.FC4,  LEst.FC4,  camp.T4)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(5,  camp.Item_No, ACT.FC5,  LEst.FC5,  camp.T5)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(6,  camp.Item_No, ACT.FC6,  LEst.FC6,  camp.T6)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(7,  camp.Item_No, ACT.FC7,  LEst.FC7,  camp.T7)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(8,  camp.Item_No, ACT.FC8,  LEst.FC8,  camp.T8)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(9,  camp.Item_No, ACT.FC9,  LEst.FC9,  camp.T9)  +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(10, camp.Item_No, ACT.FC10, LEst.FC10, camp.T10) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(11, camp.Item_No, ACT.FC11, LEst.FC11, camp.T11) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_MONTH(12, camp.Item_No, ACT.FC12, LEst.FC12, camp.T12) ) AS TOTAL_TU,

	(dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(1, ACT.FC1, 0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(2,  ACT.FC2,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(3,  ACT.FC3,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(4,  ACT.FC4,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(5,  ACT.FC5,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(6,  ACT.FC6,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(7,  ACT.FC7,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(8,  ACT.FC8,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(9,  ACT.FC9,  0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(10, ACT.FC10, 0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(11, ACT.FC11, 0, DEFAULT) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(12, ACT.FC12, 0, DEFAULT)) AS YTD,

	(dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(1, camp.Item_No, LEst.FC1, camp.T1) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(2,  camp.Item_No, LEst.FC2,  camp.T2) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(3,  camp.Item_No, LEst.FC3,  camp.T3) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(4,  camp.Item_No, LEst.FC4,  camp.T4) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(5,  camp.Item_No, LEst.FC5,  camp.T5) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(6,  camp.Item_No, LEst.FC6,  camp.T6) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(7,  camp.Item_No, LEst.FC7,  camp.T7) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(8,  camp.Item_No, LEst.FC8,  camp.T8) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(9,  camp.Item_No, LEst.FC9,  camp.T9) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(10, camp.Item_No, LEst.FC10, camp.T10) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(11, camp.Item_No, LEst.FC11, camp.T11) +
		dbo.BPT_FUNC_CAMPAIGN_SELECTOR_YTG(12, camp.Item_No, LEst.FC12, camp.T12)) AS YTG,

--- SALES REVENUE ---
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(1,  camp.Item_No,  SA.FC1,  LEst.FC1  * ED.JAN, camp.S1,  ExRates.[1])  AS SFC1,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(2,  camp.Item_No,  SA.FC2,  LEst.FC2  * ED.FEB, camp.S2,  ExRates.[2])  AS SFC2,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(3,  camp.Item_No,  SA.FC3,  LEst.FC3  * ED.MAR, camp.S3,  ExRates.[3])  AS SFC3,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(4,  camp.Item_No,  SA.FC4,  LEst.FC4  * ED.APR, camp.S4,  ExRates.[4])  AS SFC4,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(5,  camp.Item_No,  SA.FC5,  LEst.FC5  * ED.MAY, camp.S5,  ExRates.[5])  AS SFC5,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(6,  camp.Item_No,  SA.FC6,  LEst.FC6  * ED.JUN, camp.S6,  ExRates.[6])  AS SFC6,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(7,  camp.Item_No,  SA.FC7,  LEst.FC7  * ED.JUL, camp.S7,  ExRates.[7])  AS SFC7,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(8,  camp.Item_No,  SA.FC8,  LEst.FC8  * ED.AUG, camp.S8,  ExRates.[8])  AS SFC8,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(9,  camp.Item_No,  SA.FC9,  LEst.FC9  * ED.SEP, camp.S9,  ExRates.[9])  AS SFC9,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(10, camp.Item_No,  SA.FC10, LEst.FC10 * ED.OCT, camp.S10, ExRates.[10]) AS SFC10,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(11, camp.Item_No,  SA.FC11, LEst.FC11 * ED.NOV, camp.S11, ExRates.[11]) AS SFC11,
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(12, camp.Item_No,  SA.FC12, LEst.FC12 * ED.DEC, camp.S12, ExRates.[12]) AS SFC12,

	(	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(1,  camp.Item_No,  SA.FC1,  LEst.FC1  * ED.JAN,  camp.S1, ExRates.[1])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(2,  camp.Item_No,  SA.FC2,  LEst.FC2  * ED.FEB,  camp.S2, ExRates.[2])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(3,  camp.Item_No,  SA.FC3,  LEst.FC3  * ED.MAR,  camp.S3, ExRates.[3])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(4,  camp.Item_No,  SA.FC4,  LEst.FC4  * ED.APR,  camp.S4, ExRates.[4])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(5,  camp.Item_No,  SA.FC5,  LEst.FC5  * ED.MAY,  camp.S5, ExRates.[5])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(6,  camp.Item_No,  SA.FC6,  LEst.FC6  * ED.JUN,  camp.S6, ExRates.[6])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(7,  camp.Item_No,  SA.FC7,  LEst.FC7  * ED.JUL,  camp.S7, ExRates.[7])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(8,  camp.Item_No,  SA.FC8,  LEst.FC8  * ED.AUG,  camp.S8, ExRates.[8])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(9,  camp.Item_No,  SA.FC9,  LEst.FC9  * ED.SEP,  camp.S9, ExRates.[9])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(10, camp.Item_No,  SA.FC10, LEst.FC10 * ED.OCT, camp.S10, ExRates.[10]) +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(11, camp.Item_No,  SA.FC11, LEst.FC11 * ED.NOV, camp.S11, ExRates.[11]) +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(12, camp.Item_No,  SA.FC12, LEst.FC12 * ED.DEC, camp.S12, ExRates.[12]) ) AS STOTAL, 

	(	dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(1, SA.FC1, 0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(2,  SA.FC2,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(3,  SA.FC3,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(4,  SA.FC4,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(5,  SA.FC5,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(6,  SA.FC6,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(7,  SA.FC7,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(8,  SA.FC8,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(9,  SA.FC9,  0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(10, SA.FC10, 0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(11, SA.FC11, 0, 2) +
		dbo.BPT_FUNC_SIMPLE_MONTH_SELECTOR(12, SA.FC12, 0, 2)) AS SYTD,

	(	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(1,  camp.Item_No, 0, LEst.FC1  * ED.JAN,  camp.S1, ExRates.[1])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(2,  camp.Item_No, 0, LEst.FC2  * ED.FEB,  camp.S2, ExRates.[2])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(3,  camp.Item_No, 0, LEst.FC3  * ED.MAR,  camp.S3, ExRates.[3])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(4,  camp.Item_No, 0, LEst.FC4  * ED.APR,  camp.S4, ExRates.[4])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(5,  camp.Item_No, 0, LEst.FC5  * ED.MAY,  camp.S5, ExRates.[5])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(6,  camp.Item_No, 0, LEst.FC6  * ED.JUN,  camp.S6, ExRates.[6])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(7,  camp.Item_No, 0, LEst.FC7  * ED.JUL,  camp.S7, ExRates.[7])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(8,  camp.Item_No, 0, LEst.FC8  * ED.AUG,  camp.S8, ExRates.[8])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(9,  camp.Item_No, 0, LEst.FC9  * ED.SEP,  camp.S9, ExRates.[9])  +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(10, camp.Item_No, 0, LEst.FC10 * ED.OCT, camp.S10, ExRates.[10]) +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(11, camp.Item_No, 0, LEst.FC11 * ED.NOV, camp.S11, ExRates.[11]) +
		dbo.BPT_FUNC_CALCULATE_CAMPAIGN_SALES(12, camp.Item_No, 0, LEst.FC12 * ED.DEC, camp.S12, ExRates.[12]) ) AS SYTG, 

	COALESCE (ACT.Total, 0)  AS [Total ACT], 
	COALESCE (BUD.Total, 0)  AS [Total BUD], 
	COALESCE (LEst.Total, 0) AS [Total LEst],
	COALESCE (PY.Total, 0)	 AS [Total PY], 

--- PRICES ---
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(1,  camp.[Item_No], ED.JAN, ExRates.[1],  camp.S1 , camp.T1 , 2 ) AS [VKPREIS01],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(2,  camp.[Item_No], ED.FEB, ExRates.[2],  camp.S2 , camp.T2 , 2 ) AS [VKPREIS02],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(3,  camp.[Item_No], ED.MAR, ExRates.[3],  camp.S3 , camp.T3 , 2 ) AS [VKPREIS03],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(4,  camp.[Item_No], ED.APR, ExRates.[4],  camp.S4 , camp.T4 , 2 ) AS [VKPREIS04],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(5,  camp.[Item_No], ED.MAY, ExRates.[5],  camp.S5 , camp.T5 , 2 ) AS [VKPREIS05],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(6,  camp.[Item_No], ED.JUN, ExRates.[6],  camp.S6 , camp.T6 , 2 ) AS [VKPREIS06],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(7,  camp.[Item_No], ED.JUL, ExRates.[7],  camp.S7 , camp.T7 , 2 ) AS [VKPREIS07],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(8,  camp.[Item_No], ED.AUG, ExRates.[8],  camp.S8 , camp.T8 , 2 ) AS [VKPREIS08],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(9,  camp.[Item_No], ED.SEP, ExRates.[9],  camp.S9 , camp.T9 , 2 ) AS [VKPREIS09],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(10, camp.[Item_No], ED.OCT, ExRates.[10], camp.S10, camp.T10, 2 ) AS [VKPREIS10],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(11, camp.[Item_No], ED.NOV, ExRates.[11], camp.S11, camp.T11, 2 ) AS [VKPREIS11],
	dbo.BPT_FUNC_CALCULATE_CAMPAIGN_PRICE(12, camp.[Item_No], ED.DEC, ExRates.[12], camp.S12, camp.T12, 2 ) AS [VKPREIS12],


	CF.C_FLAG

FROM (
	
	(SELECT DISTINCT KRG, Item_No FROM dbo.BPT_IMPORT_DBSALES) AS FL 

	LEFT OUTER JOIN
		(SELECT 
			'ACT' AS BUDGETNAME, 
			[YEAR], [KRG], [Item_No], 
			COALESCE ([1], 0) AS FC1, 
			COALESCE ([2], 0) AS FC2, 
			COALESCE ([3], 0) AS FC3, 
			COALESCE ([4], 0) AS FC4, 
			COALESCE ([5], 0) AS FC5, 
			COALESCE ([6], 0) AS FC6, 
			COALESCE ([7], 0) AS FC7, 
			COALESCE ([8], 0) AS FC8, 
			COALESCE ([9], 0) AS FC9,
			COALESCE ([10], 0) AS FC10, 
			COALESCE ([11], 0) AS FC11, 
			COALESCE ([12], 0) AS FC12, 
			(COALESCE ([1], 0) 
			+ COALESCE ([2], 0) 
			+ COALESCE ([3], 0) 
			+ COALESCE ([4], 0) 
			+ COALESCE ([5], 0) 
			+ COALESCE ([6], 0) 
			+ COALESCE ([7], 0) 
			+ COALESCE ([8], 0) 
			+ COALESCE ([9], 0) 
			+ COALESCE ([10], 0) 
			+ COALESCE ([11], 0) 
			+ COALESCE ([12], 0)) AS Total
		FROM  (SELECT [YEAR], [Month], [KRG], [Item_No], [Quantity_ACT] FROM [BPT_IMPORT_DBSALES]) src 
		PIVOT (sum(Quantity_ACT) FOR Month IN ([1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12])) piv
		WHERE [YEAR] = (SELECT [Year] FROM [BPT_BUD_TEMPLATE_PM])) 
	AS ACT ON FL.KRG = ACT.KRG AND FL.Item_No = ACT.Item_No 

	LEFT OUTER JOIN
		(SELECT 'BUD' AS BUDGETNAME, 
			[YEAR], [KRG], [Item_No], 
			COALESCE ([1], 0) AS FC1, 
			COALESCE ([2], 0) AS FC2, 
			COALESCE ([3], 0) AS FC3, 
			COALESCE ([4], 0) AS FC4, 
			COALESCE ([5], 0) AS FC5, 
			COALESCE ([6], 0) AS FC6, 
			COALESCE ([7], 0) AS FC7, 
			COALESCE ([8], 0) AS FC8, 
			COALESCE ([9], 0) AS FC9, 
			COALESCE ([10], 0) AS FC10, 
			COALESCE ([11], 0) AS FC11, 
			COALESCE ([12], 0) AS FC12, 
			(COALESCE ([1], 0) 
			+ COALESCE ([2], 0)
			+ COALESCE ([3], 0) 
			+ COALESCE ([4], 0) 
			+ COALESCE ([5], 0) 
			+ COALESCE ([6], 0) 
			+ COALESCE ([7], 0) 
			+ COALESCE ([8], 0) 
			+ COALESCE ([9], 0) 
			+ COALESCE ([10], 0) 
			+ COALESCE ([11], 0) 
			+ COALESCE ([12], 0)) AS Total
		FROM  (SELECT [YEAR], [Month], [KRG], [Item_No], [Quantity_BUD] FROM [BPT_IMPORT_DBSALES]) src 
		PIVOT (sum(Quantity_BUD) FOR Month IN ([1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12])) piv
		WHERE [YEAR] = (SELECT [Year] FROM [BPT_BUD_TEMPLATE_PM])) 
	AS BUD ON FL.KRG = BUD.KRG AND FL.Item_No = BUD.Item_No 

	LEFT OUTER JOIN
		(SELECT 
			'LEst' AS BUDGETNAME, 
			[YEAR], [KRG], [Item_No], 
			COALESCE ([1], 0) AS FC1, 
			COALESCE ([2], 0) AS FC2, 
			COALESCE ([3], 0) AS FC3, 
			COALESCE ([4], 0) AS FC4, 
			COALESCE ([5], 0) AS FC5, 
			COALESCE ([6], 0) AS FC6, 
			COALESCE ([7], 0) AS FC7, 
			COALESCE ([8], 0) AS FC8, 
			COALESCE ([9], 0) AS FC9, 
			COALESCE ([10], 0) AS FC10, 
			COALESCE ([11], 0) AS FC11, 
			COALESCE ([12], 0) AS FC12, 
			(COALESCE ([1], 0) 
			+ COALESCE ([2], 0) 
			+ COALESCE ([3], 0)
			+ COALESCE ([4], 0) 
			+ COALESCE ([5], 0) 
			+ COALESCE ([6], 0) 
			+ COALESCE ([7], 0) 
			+ COALESCE ([8], 0) 
			+ COALESCE ([9], 0) 
			+ COALESCE ([10], 0) 
			+ COALESCE ([11], 0) 
			+ COALESCE ([12], 0)) AS Total
		FROM  (SELECT [YEAR], [Month], [KRG], [Item_No], [Quantity_LEst] FROM [BPT_IMPORT_DBSALES]) src 
		PIVOT (sum([Quantity_LEst]) FOR Month IN ([1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12])) piv
		WHERE [YEAR] = (SELECT [Year] FROM [BPT_BUD_TEMPLATE_PM])) 
	AS LEst ON FL.KRG = LEst.KRG AND FL.Item_No = LEst.Item_No 

	LEFT OUTER JOIN
		(SELECT 
			'PY' AS BUDGETNAME, 
			[YEAR], [KRG], [Item_No], 
			COALESCE ([1], 0) AS FC1, 
			COALESCE ([2], 0) AS FC2, 
			COALESCE ([3], 0) AS FC3, 
			COALESCE ([4], 0) AS FC4, 
			COALESCE ([5], 0) AS FC5, 
			COALESCE ([6], 0) AS FC6, 
			COALESCE ([7], 0) AS FC7, 
			COALESCE ([8], 0) AS FC8, 
			COALESCE ([9], 0) AS FC9, 
			COALESCE ([10], 0) AS FC10, 
			COALESCE ([11], 0) AS FC11, 
			COALESCE ([12], 0) AS FC12, 
			(COALESCE ([1], 0) 
			+ COALESCE ([2], 0) 
			+ COALESCE ([3], 0) 
			+ COALESCE ([4], 0) 
			+ COALESCE ([5], 0) 
			+ COALESCE ([6], 0) 
			+ COALESCE ([7], 0) 
			+ COALESCE ([8], 0) 
			+ COALESCE ([9], 0) 
			+ COALESCE ([10], 0) 
			+ COALESCE ([11], 0) 
			+ COALESCE ([12], 0)) AS Total
		FROM  (SELECT [YEAR], [Month], [KRG], [Item_No], [Quantity_ACT] FROM [BPT_IMPORT_DBSALES]) src 
		PIVOT (sum(Quantity_ACT) FOR Month IN ([1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12])) piv
		WHERE [YEAR] = (SELECT [Year] -1 FROM [BPT_BUD_TEMPLATE_PM])) 
	AS PY ON FL.KRG = PY.KRG AND FL.Item_No = PY.Item_No
) 


LEFT OUTER JOIN
	(SELECT
		'Sales ACT' AS BUDGETNAME, 
		[YEAR], [KRG], [Item_No], 
		COALESCE ([1], 0) AS FC1, 
		COALESCE ([2], 0) AS FC2,
		COALESCE ([3], 0) AS FC3,
		COALESCE ([4], 0) AS FC4,
		COALESCE ([5], 0) AS FC5, 
		COALESCE ([6], 0) AS FC6, 
		COALESCE ([7], 0) AS FC7, 
		COALESCE ([8], 0) AS FC8, 
		COALESCE ([9], 0) AS FC9, 
		COALESCE ([10], 0) AS FC10, 
		COALESCE ([11], 0) AS FC11, 
		COALESCE ([12], 0) AS FC12, 
		(COALESCE ([1], 0) 
		+ COALESCE ([2], 0) 
		+ COALESCE ([3], 0) 
		+ COALESCE ([4], 0) 
		+ COALESCE ([5], 0) 
		+ COALESCE ([6], 0) 
		+ COALESCE ([7], 0) 
		+ COALESCE ([8], 0) 
		+ COALESCE ([9], 0) 
		+ COALESCE ([10], 0) 
		+ COALESCE ([11], 0) 
		+ COALESCE ([12], 0)) AS Total
	FROM (SELECT [YEAR], [Month], [KRG], [Item_No], [ACT] FROM [BPT_IMPORT_DBSALES]) src 
	PIVOT (sum(ACT) FOR Month IN ([1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12])) piv
    WHERE [YEAR] = (SELECT [Year] FROM [BPT_BUD_TEMPLATE_PM])) 
AS SA ON FL.KRG = SA.KRG AND FL.Item_No = SA.Item_No 


--Combining with Campaign 
FULL OUTER JOIN [BPT_CAMPAIGNS_WS_PIV_V] AS camp  
	ON  FL.[KRG]	 = camp.[KRG]	  COLLATE SQL_Latin1_General_CP1_CI_AS 
	AND FL.[Item_No] = camp.[Item_No] COLLATE SQL_Latin1_General_CP1_CI_AS 

--Combining with Exceldebitors
FULL OUTER JOIN [BPT_EXCELDEBITORS] AS ED --(SELECT * FROM [BPT_EXCELDEBITORS] WHERE [Current_Price_Start_Date] IS NOT NULL AND [Current_Price_End_Date] IS NOT NULL) AS ED 
	ON  (ED.[Item No_] = FL.Item_No)
	AND (ED.[KRG] = FL.[KRG])

--Mapping debitor
LEFT OUTER JOIN [BPT_EXCELDEBITORS] AS D 
  ON D.[KRG] = FL.[KRG] 
  OR D.[KRG] = camp.[KRG] COLLATE SQL_Latin1_General_CP1_CI_AS

--Mapping KRG
LEFT OUTER JOIN [KSASQL01\NAV].[BC-LIVE].dbo.[Kägi Söhne AG$Customer$437dbf0e-84ff-417a-965d-ed2bb9650972] AS C 
	ON CAST(C.[No_] AS varchar) = CAST(ED.[Debitor] AS varchar)

--Loading exchange rates for campaigns
LEFT OUTER JOIN [BPT_EXCHANGEMATRIX] AS ExRates
	ON camp.[Currency Code] COLLATE SQL_Latin1_General_CP1_CI_AS = ExRates.[Currency Code]
	AND (SELECT [Year] FROM [BPT_BUD_TEMPLATE_PM]) = ExRates.[Year]

--Load Prices - Prices are undergoing a discount change in the exceldebitors. This matrix can NOT be used and the correct calculations shifted to Exceldebitors
-- LEFT OUTER JOIN
-- [dbApparo_DEV_Data].[dbo].[BPT_PRICEMATRIX] AS PR ON PR.[Item No_] = FL.Item_No AND PR.[Sales Code] COLLATE SQL_Latin1_General_CP1_CI_AS = C.[Customer Price Group] 

--Load Prices 


--Mapping flag Campaigns
LEFT OUTER JOIN [BPT_CAMPAIGNS_FLAG_V] AS CF
	ON  CF.KRG = FL.KRG COLLATE SQL_Latin1_General_CP1_CI_AS 
	AND CF.Item_No = FL.Item_No COLLATE SQL_Latin1_General_CP1_CI_AS


--Filter those not visible
WHERE (ED.[Current_Price_Start_Date] IS NOT NULL AND ED.[Current_Price_End_Date] IS NOT NULL)

OR    ACT.Total		> 0 
OR 	  BUD.Total		> 0 
OR    LEst.Total	> 0 
OR    PY.Total	  	> 0 
OR    camp.T_Total 	> 0


GO


