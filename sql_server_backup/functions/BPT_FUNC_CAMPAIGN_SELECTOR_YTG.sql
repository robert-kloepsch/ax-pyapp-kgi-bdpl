USE [dbApparo_DEV_Data]
GO
/****** Object:  UserDefinedFunction [dbo].[BPT_FUNC_CAMPAIGN_SELECTOR_YTG]    Script Date: 4/21/2023 1:46:25 PM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
-- =============================================
-- Author:		Markus Kessler
-- Create date: 19.04.2023
-- Last change: 19.04.2023
-- Description:	Function to choose either latest estimate or the campaign value
--				dependent on current month and the item name. Other than in
--				_SELECTOR_MONTH, actuals are not needed and set to 0.
-- =============================================
ALTER FUNCTION [dbo].[BPT_FUNC_CAMPAIGN_SELECTOR_YTG]
(
	-- Add the parameters for the function here
	@Month INT,
	@ItemName Varchar(50),
	@LatestEstimate FLOAT,
	@Campaign FLOAT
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
			THEN 0
			ELSE CASE 
				WHEN @ItemName LIKE '%Campaign' 
				THEN @Campaign
				ELSE @LatestEstimate
			END 
		END
	);
	-- Return the result of the function
	RETURN ROUND(COALESCE(@Result, 0),0)
	
END

