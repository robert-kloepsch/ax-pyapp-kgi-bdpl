USE [dbApparo_DEV_Data]
GO
/****** Object:  UserDefinedFunction [dbo].[BPT_FUNC_CALCULATE_CAMPAIGN_PRICE]    Script Date: 8/25/2023 1:46:25 PM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
-- =============================================
-- Author:		Markus Kessler
-- Create date: 16.10.2023
-- Last change: 16.10.2023
-- Description:	Function to calculate a price when
--              campaigns are being loaded
-- =============================================
ALTER FUNCTION [dbo].[BPT_FUNC_CALCULATE_CAMPAIGN_PRICE]
(
	-- Add the parameters for the function here
	@Month INT,
	@CampaignItemNo VARCHAR (50),
	@ExcelDebitor FLOAT,
	@ExchangeRate FLOAT,
	@Sales FLOAT,
    @TradingUnits FLOAT,
	@RoundingDecimal INT = 0	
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
			WHEN @CampaignItemNo IS NULL
			THEN @ExcelDebitor
			ELSE
				CASE
					WHEN @TradingUnits > 0
					THEN 
						(@Sales / @TradingUnits) * COALESCE(@ExchangeRate, 1)
					ELSE NULL
				END
		END
	);
	
	-- Return the result of the function
	RETURN ROUND(COALESCE(@Result, 0), @RoundingDecimal)
	
END