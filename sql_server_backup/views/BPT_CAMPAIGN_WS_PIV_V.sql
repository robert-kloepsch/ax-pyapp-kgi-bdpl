USE [dbApparo_DEV_Data]
GO

/****** Object:  View [dbo].[BPT_CAMPAIGNS_WS_PIV_V]    Script Date: 11/6/2023 8:00:14 AM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO







ALTER VIEW [dbo].[BPT_CAMPAIGNS_WS_PIV_V]
AS

SELECT
		t.[YEAR],
		t.[KRG],
		t.[Item_No] + ' Campaign' AS [Item_No],
		t.[Currency Code],
		COALESCE(t.[1],0)	AS T1, 
		COALESCE(t.[2],0)	AS T2, 
		COALESCE(t.[3],0)	AS T3, 
		COALESCE(t.[4],0)	AS T4, 
		COALESCE(t.[5],0)	AS T5, 
		COALESCE(t.[6],0)	AS T6, 
		COALESCE(t.[7],0)	AS T7, 
		COALESCE(t.[8],0)	AS T8, 
		COALESCE(t.[9],0)	AS T9, 
		COALESCE(t.[10],0)	AS T10, 
		COALESCE(t.[11],0)	AS T11, 
		COALESCE(t.[12],0)	AS T12,

		(COALESCE(t.[1],0)
			+ COALESCE(t.[2],0)
			+ COALESCE(t.[3],0)	 
			+ COALESCE(t.[4],0) 
			+ COALESCE(t.[5],0)
			+ COALESCE(t.[6],0)
			+ COALESCE(t.[7],0)
			+ COALESCE(t.[8],0)
			+ COALESCE(t.[9],0)
			+ COALESCE(t.[10],0)
			+ COALESCE(t.[11],0)
			+ COALESCE(t.[12],0)) AS T_Total,

		COALESCE(s.[1],0)	AS S1, 
		COALESCE(s.[2],0)	AS S2, 
		COALESCE(s.[3],0)	AS S3, 
		COALESCE(s.[4],0)	AS S4, 
		COALESCE(s.[5],0)	AS S5, 
		COALESCE(s.[6],0)	AS S6, 
		COALESCE(s.[7],0)	AS S7, 
		COALESCE(s.[8],0)	AS S8, 
		COALESCE(s.[9],0)	AS S9, 
		COALESCE(s.[10],0)	AS S10, 
		COALESCE(s.[11],0)	AS S11, 
		COALESCE(s.[12],0)	AS S12,

		(COALESCE(s.[1],0)
			+ COALESCE(s.[2],0)
			+ COALESCE(s.[3],0)	 
			+ COALESCE(s.[4],0) 
			+ COALESCE(s.[5],0)
			+ COALESCE(s.[6],0)
			+ COALESCE(s.[7],0)
			+ COALESCE(s.[8],0)
			+ COALESCE(s.[9],0)
			+ COALESCE(s.[10],0)
			+ COALESCE(s.[11],0)
			+ COALESCE(s.[12],0)) AS S_Total

FROM(
    SELECT * 
    FROM(
        SELECT [YEAR], [Month], [KRG], [Item_No], [TU_LE_CAM], [Currency Code]
		FROM   [dbApparo_DEV_Data].[dbo].[BPT_CAMPAIGNS_BUD_LE_V]) src PIVOT (sum(TU_LE_CAM) FOR Month IN ([1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12])) piv
    WHERE [YEAR] = (SELECT [Year] FROM [dbApparo_DEV_Data].[dbo].[BPT_BUD_TEMPLATE_PM])) AS t

INNER JOIN(
    SELECT * 
    FROM(
        SELECT [YEAR], [Month], [KRG], [Item_No], [LE_CAM]
		FROM   [dbApparo_DEV_Data].[dbo].[BPT_CAMPAIGNS_BUD_LE_V]) src PIVOT (sum(LE_CAM) FOR Month IN ([1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12])) piv
    WHERE [YEAR] = (SELECT [Year] FROM [dbApparo_DEV_Data].[dbo].[BPT_BUD_TEMPLATE_PM])) AS s

ON t.[YEAR] = s.[YEAR] AND t.[KRG] = s.[KRG] AND t.[Item_No] = s.[Item_No]


GO


