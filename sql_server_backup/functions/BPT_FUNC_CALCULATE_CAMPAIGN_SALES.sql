USE [dbApparo_DEV_Data]
GO
/****** Object:  UserDefinedFunction [dbo].BPT_FUNC_CALCULATE_CAMPAIGN_SALES]    Script Date: 4/21/2023 1:44:04 PM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
-- =============================================
-- Author:		Markus Kessler
-- Create date: 09.03.2023
-- Last change: 19.04.2023
-- Description:	Function to choose either actual, latest estimate or the 
--				campaign value dependent on current month or the item name
-- =============================================
ALTER FUNCTION [dbo].[BPT_FUNC_CALCULATE_CAMPAIGN_SALES]
(
	-- Add the parameters for the function here
	@Month INT,
	@ItemName Varchar(50),
	@Actual FLOAT,
	@LatestEstimate FLOAT,
	@Campaign FLOAT,
	@ExchangeRate FLOAT
)
RETURNS FLOAT
AS
BEGIN
	DECLARE @BudgetYear INT
	SET @BudgetYear = (SELECT [Year] FROM [BPT_BUD_TEMPLATE_PM]);
	
	-- Declare the return variable here
	DECLARE @Result FLOAT
	SET @Result = (
		CASE 
			WHEN GETDATE() > EOMONTH(DATEFROMPARTS(@BudgetYear, @Month, 1))
			THEN @Actual
			ELSE CASE 
				WHEN @ItemName LIKE '%Campaign' 
				THEN @Campaign * COALESCE(@ExchangeRate, 1)
				ELSE @LatestEstimate
			END 
		END
	);
	
	-- Return the result of the function
	RETURN ROUND(COALESCE(@Result, 0),0)
	
END

