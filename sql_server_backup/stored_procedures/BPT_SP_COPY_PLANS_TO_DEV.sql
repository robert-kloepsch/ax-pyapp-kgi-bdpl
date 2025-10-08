USE [dbApparo_DEV_Data]
GO
/****** Object:  StoredProcedure [dbo].[BPT_SP_COPY_PLANS_TO_DEV]    Script Date: 5/11/2023 11:45:02 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
-- =============================================
-- Author:		Markus Kessler
-- Create date: 11.05.2023
-- Last change: 11.05.2023
-- Description:	To mirror the actions and plannings the users do and 
--				create on production, this procedure removes the 
--				worksheet table on dev and copies it from prod.
-- =============================================
ALTER PROCEDURE [dbo].[BPT_SP_COPY_PLANS_TO_DEV]
AS
BEGIN
	-- SET NOCOUNT ON added to prevent extra result sets from
	-- interfering with SELECT statements.
	SET NOCOUNT ON;

    -- Removing worksheet table on dev and copying from prd
	DROP TABLE    [dbApparo_DEV_Data].[dbo].[BPT_TU_WORKSHEET]
	SELECT * INTO [dbApparo_DEV_Data].[dbo].[BPT_TU_WORKSHEET]
	FROM          [dbApparo_PRD_Data].[dbo].[BPT_TU_WORKSHEET]

END
