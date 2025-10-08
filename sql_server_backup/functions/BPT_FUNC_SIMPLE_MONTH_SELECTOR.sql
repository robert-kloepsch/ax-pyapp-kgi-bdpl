USE [dbApparo_DEV_Data]
GO
/****** Object:  UserDefinedFunction [dbo].[BPT_FUNC_SIMPLE_MONTH_SELECTOR]    Script Date: 8/25/2023 1:46:25 PM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
-- =============================================
-- Author:		Markus Kessler
-- Create date: 25.08.2023
-- Last change: 25.08.2023
-- Description:	Function to return eather value A or B depending on if
--              the given month of the budget year has passed or not
-- =============================================
ALTER FUNCTION [dbo].[BPT_FUNC_SIMPLE_MONTH_SELECTOR]
(
	-- Add the parameters for the function here
	@Month INT,
	@ValueA FLOAT,
    @ValueB FLOAT,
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
			WHEN GETDATE() > EOMONTH(DATEFROMPARTS(@BudgetYear, @Month, 1))
			THEN @ValueA
			ELSE @ValueB
		END
	);
	-- Return the result of the function
	RETURN ROUND(COALESCE(@Result, 0), @RoundingDecimal)
	
END

