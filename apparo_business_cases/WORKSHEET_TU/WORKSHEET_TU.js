//-------------------------------------------------------------------------------------------
// SECTION1 - sum of a product was changed (Total TU changed)

$(document).on('change', '.jsID_E_0_14', function(){

   // get current value of the sum widget:
   var myValue = getAfeTableWidgetNumValue(this, '.jsID_E_0_14');

   var VK1        = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
   var VK2        = getAfeTableWidgetNumValue(this, '.jsID_E_0_33');
   var VK3        = getAfeTableWidgetNumValue(this, '.jsID_E_0_34');
   var VK4        = getAfeTableWidgetNumValue(this, '.jsID_E_0_35');
   var VK5        = getAfeTableWidgetNumValue(this, '.jsID_E_0_36');
   var VK6        = getAfeTableWidgetNumValue(this, '.jsID_E_0_37');
   var VK7        = getAfeTableWidgetNumValue(this, '.jsID_E_0_38');
   var VK8        = getAfeTableWidgetNumValue(this, '.jsID_E_0_39');
   var VK9        = getAfeTableWidgetNumValue(this, '.jsID_E_0_40');
   var VK10       = getAfeTableWidgetNumValue(this, '.jsID_E_0_41');
   var VK11       = getAfeTableWidgetNumValue(this, '.jsID_E_0_42');
   var VK12       = getAfeTableWidgetNumValue(this, '.jsID_E_0_43');


   // Date calculations...
   var currentDate     = new Date();
   var currentMonth    = currentDate.getMonth() +1;
   var months          = 13 - currentMonth;

   //calculate sum of values in the past
   var sumOfPast = 0;

   if (currentMonth >= 2 ) { sumOfPast =             getAfeTableWidgetNumValue(this,'.jsID_E_0_2'  ); };
   if (currentMonth >= 3 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_3'  ); };
   if (currentMonth >= 4 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_4'  ); };
   if (currentMonth >= 5 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_5'  ); };
   if (currentMonth >= 6 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_6'  ); };
   if (currentMonth >= 7 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_7'  ); };
   if (currentMonth >= 8 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_8'  ); };
   if (currentMonth >= 9 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_9'  ); };
   if (currentMonth >= 10) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_10'); };
   if (currentMonth >= 11) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_11'); };
   if (currentMonth == 12) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_12'); };

   // change values of future months and current only
   // toFixed(2) rounds the value to 2 decimal places, but the result is string. The '+' in the begin convert this string into English number
   var calcValueNum = + (((myValue-sumOfPast) / months).toFixed(0));
   if (currentMonth == 1 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_2', calcValueNum); }
   if (currentMonth == 1 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_18', calcValueNum * VK1); }
   if (currentMonth <= 2 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_3', calcValueNum); }
   if (currentMonth <= 2 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_19', calcValueNum * VK2); }
   if (currentMonth <= 3 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_4', calcValueNum); }
   if (currentMonth <= 3 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_20', calcValueNum * VK3); }
   if (currentMonth <= 4 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_5', calcValueNum); }
   if (currentMonth <= 4 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_21', calcValueNum * VK4); }
   if (currentMonth <= 5 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_6', calcValueNum); }
   if (currentMonth <= 5 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_22', calcValueNum * VK5); }
   if (currentMonth <= 6 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_7', calcValueNum); }
   if (currentMonth <= 6 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_23', calcValueNum * VK6); }
   if (currentMonth <= 7 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_8', calcValueNum); }
   if (currentMonth <= 7 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_24', calcValueNum * VK7); }
   if (currentMonth <= 8 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_9', calcValueNum); }
   if (currentMonth <= 8 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_25', calcValueNum * VK8); }
   if (currentMonth <= 9 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_10', calcValueNum); }
   if (currentMonth <= 9 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_26', calcValueNum * VK9); }
   if (currentMonth <= 10) { setAfeTableWidgetNumValue(this,'.jsID_E_0_11', calcValueNum); }
   if (currentMonth <= 10 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_27', calcValueNum * VK10); }
   if (currentMonth <= 11) { setAfeTableWidgetNumValue(this,'.jsID_E_0_12', calcValueNum); }
   if (currentMonth <= 11 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_28', calcValueNum * VK11); }
   if (currentMonth <= 12) { setAfeTableWidgetNumValue(this,'.jsID_E_0_13', calcValueNum); }
   if (currentMonth <= 12 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_29', calcValueNum * VK12); }

   // Total TU
   {setAfeTableWidgetNumValue(this,'.jsID_E_0_14', myValue ); }
   // YTD TU  (value should not change)
   {setAfeTableWidgetNumValue(this,'.jsID_E_0_16', sumOfPast/(currentMonth-1)); }
   // YTG TU
   {setAfeTableWidgetNumValue(this,'.jsID_E_0_17', (myValue-sumOfPast)/months); }

   // Total Sales - Has to be recalculated due to different Price possibilities
   var TotalSales =
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_18')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_19')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_20')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_21')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_22')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_23')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_24')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_25')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_26')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_27')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_28')
   + getAfeTableWidgetNumValue(this, '.jsID_E_0_29');
   {setAfeTableWidgetNumValue(this,'.jsID_E_0_15', TotalSales); }

   // YTD Sales
   // {setAfeTableWidgetNumValue(this,'.jsID_E_0_30', (sumOfPast/(currentMonth-1) )* VK12 ); }

   // YTG Sales - Recalculate the sales YTG due to differences in prices

   //calculate sum of values in the past
   var sumOfPastYTG = 0;
   if (currentMonth >= 2 ) { sumOfPastYTG = getAfeTableWidgetNumValue(this,'.jsID_E_0_18'); };
   if (currentMonth >= 3 ) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_19'); };
   if (currentMonth >= 4 ) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_20'); };
   if (currentMonth >= 5 ) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_21'); };
   if (currentMonth >= 6 ) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_22'); };
   if (currentMonth >= 7 ) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_23'); };
   if (currentMonth >= 8 ) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_24'); };
   if (currentMonth >= 9 ) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_25'); };
   if (currentMonth >= 10) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_26'); };
   if (currentMonth >= 11) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_27'); };
   if (currentMonth == 12) { sumOfPastYTG = sumOfPastYTG + getAfeTableWidgetNumValue(this,'.jsID_E_0_28'); };
   {setAfeTableWidgetNumValue(this,'.jsID_E_0_31', ((TotalSales-sumOfPastYTG)/months) ); }

   // because the particular values may be rounded, recalculate the SUM in order to reflect the sum of rounded values
   calculateYearSum(this);
})

//-------------------------------------------------------------------------------------------
// SECTION 2 - Change on month

$(document).on('change', '.jsID_E_0_2', function(){                                // If TU 1 changes
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_2');
   var VK1               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');        // Read VKPreis 1
   setAfeTableWidgetNumValue(this,'.jsID_E_0_18', RecalcSm * VK1);                 // And recalculate Sales 1
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_3', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_3');
   var VK2               = getAfeTableWidgetNumValue(this, '.jsID_E_0_33');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_19', RecalcSm * VK2);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_4', function(){ 
   var RecalcSm      = getAfeTableWidgetNumValue(this, '.jsID_E_0_4');
   var VK3                = getAfeTableWidgetNumValue(this, '.jsID_E_0_34');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_20', RecalcSm * VK3);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_5', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_5');
   var VK4               = getAfeTableWidgetNumValue(this, '.jsID_E_0_35');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_21', RecalcSm * VK4);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_6', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_6');
   var VK5               = getAfeTableWidgetNumValue(this, '.jsID_E_0_36');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_22', RecalcSm * VK5);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_7', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_7');
   var VK6               = getAfeTableWidgetNumValue(this, '.jsID_E_0_37');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_23', RecalcSm * VK6);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_8', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_8');
   var VK7               = getAfeTableWidgetNumValue(this, '.jsID_E_0_38');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_24', RecalcSm * VK7);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_9', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_9');
   var VK8               = getAfeTableWidgetNumValue(this, '.jsID_E_0_39');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_25', RecalcSm * VK8);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_10', function(){
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_10');
   var VK9               = getAfeTableWidgetNumValue(this, '.jsID_E_0_40');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_26', RecalcSm * VK9);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_11', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_11');
   var VK10               = getAfeTableWidgetNumValue(this, '.jsID_E_0_41');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_27', RecalcSm * VK10);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_12', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_12');
   var VK11               = getAfeTableWidgetNumValue(this, '.jsID_E_0_42');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_28', RecalcSm * VK11);
   calculateYearSum(this);})
$(document).on('change', '.jsID_E_0_13', function(){ 
   var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_13');
   var VK12               = getAfeTableWidgetNumValue(this, '.jsID_E_0_43');
   setAfeTableWidgetNumValue(this,'.jsID_E_0_29', RecalcSm * VK12);
   calculateYearSum(this);})

// make a sum of all months of the current product
function calculateYearSum(elem) {

   var currentDate     = new Date();
   var currentMonth   = currentDate.getMonth() +1;
   var months            = 13 - currentMonth;

   var sumOfPast = 0;
   if (currentMonth >= 2 )  { sumOfPast =             getAfeTableWidgetNumValue(elem,'.jsID_E_0_2'  ); };
   if (currentMonth >= 3 )  { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_3'  ); };
   if (currentMonth >= 4 )  { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_4'  ); };
   if (currentMonth >= 5 )  { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_5'  ); };
   if (currentMonth >= 6 )  { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_6'  ); };
   if (currentMonth >= 7 )  { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_7'  ); };
   if (currentMonth >= 8 )  { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_8'  ); };
   if (currentMonth >= 9 )  { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_9'  ); };
   if (currentMonth >= 10) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_10'); };
   if (currentMonth >= 11) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_11'); };
   if (currentMonth == 12) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(elem,'.jsID_E_0_12'); };

   var yearSum =             getAfeTableWidgetNumValue(elem,'.jsID_E_0_2');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_3');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_4');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_5');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_6');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_7');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_8');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_9');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_10');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_11');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_12');
   yearSum = yearSum + getAfeTableWidgetNumValue(elem,'.jsID_E_0_13');

   // Set variables for Sales. Needs to be calculated through the months since Prices vary----------------------------------------------------------

   var sumOfPastMSales = 0;
   if (currentMonth >= 2 ) { sumOfPastM = getAfeTableWidgetNumValue(this,'.jsID_E_0_18'); };
   if (currentMonth >= 3 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_19'); };
   if (currentMonth >= 4 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_20'); };
   if (currentMonth >= 5 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_21'); };
   if (currentMonth >= 6 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_22'); };
   if (currentMonth >= 7 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_23'); };
   if (currentMonth >= 8 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_24'); };
   if (currentMonth >= 9 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_25'); };
   if (currentMonth >= 10) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_26'); };
   if (currentMonth >= 11) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_27'); };
   if (currentMonth == 12) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_28'); };

   var yearSumSales =                      getAfeTableWidgetNumValue(elem,'.jsID_E_0_18');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_19');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_20');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_21');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_22');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_23');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_24');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_25');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_26');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_27');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_28');
   yearSumSales = yearSumSales + getAfeTableWidgetNumValue(elem,'.jsID_E_0_29');

   // recalculate all month sums of all products ------------------------------------------------------------------------------------------------------------------
   calculateColumnSums();

   // set sum of year of current product
   setAfeTableWidgetNumValue(elem, '.jsID_E_0_14', yearSum);

   // recalculate Total Sales
   setAfeTableWidgetNumValue(elem, '.jsID_E_0_15', yearSumSales);


   // Recalc YTG TU
   setAfeTableWidgetNumValue(elem,'.jsID_E_0_17',  (yearSum - sumOfPast)/months) ; 

   //  Recalc YTG Sales
   setAfeTableWidgetNumValue(elem,'.jsID_E_0_31', (yearSumSales-sumOfPastMSales)/months) ; 

   }


// SECTION 3 - Auto recalculate
//-------------------------------------------------------------------------------------------

// recalc all month sums
function calculateColumnSums() {
   var m; 

   m = getAfeTableColumnFunction('.jsID_E_0_18', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_2', m);
   m = getAfeTableColumnFunction('.jsID_E_0_19', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_3', m);
   m = getAfeTableColumnFunction('.jsID_E_0_20', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_4', m);
   m = getAfeTableColumnFunction('.jsID_E_0_21', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_5', m);
   m = getAfeTableColumnFunction('.jsID_E_0_22', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_6', m);
   m = getAfeTableColumnFunction('.jsID_E_0_23', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_7', m);
   m = getAfeTableColumnFunction('.jsID_E_0_24', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_8', m);
   m = getAfeTableColumnFunction('.jsID_E_0_25', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_9', m);
   m = getAfeTableColumnFunction('.jsID_E_0_26', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_10', m);
   m = getAfeTableColumnFunction('.jsID_E_0_27', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_11', m);
   m = getAfeTableColumnFunction('.jsID_E_0_28', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_12', m);
   m = getAfeTableColumnFunction('.jsID_E_0_29', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_13', m);
   m = getAfeTableColumnFunction('.jsID_E_0_30', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_14', m);


   // calc total sum and display it, value is the sum of all products
   setAfeWidgetNumValue( '.jsID_C_0_14',
   getAfeTableColumnFunction('.jsID_E_0_18', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_19', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_20', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_21', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_22', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_23', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_24', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_25', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_26', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_27', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_28', 'sum') +
   getAfeTableColumnFunction('.jsID_E_0_29', 'sum') );
   }

   $(document).ready(function(){

   // pressing enter key means new event and not making submit
   disableFormSubmitOnEnter();
})

function onAfeFormReload() {
   $(document).ready(function(){
      // Business Case after submit (e.g. pressing OK button) is calling this function automatically
      disableFormSubmitOnEnter();
      // calc month sums:
      calculateColumnSums();
   })
}


