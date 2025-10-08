//-------------------------------------------------------------------------------------------
// sum of a product was changed

$(document).on('change', '.jsID_E_0_14', function(){

    // get current value of the sum widget:
     var myValue = getAfeTableWidgetNumValue(this, '.jsID_E_0_14');
     var VK          = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
    
    // Date calculations...
     var currentDate = new Date();
     var currentMonth = currentDate.getMonth() +2;
     var months = 13 - currentMonth;
    
     //calculate sum of values in the past
     var sumOfPast = 0;
    
     if (currentMonth >= 2 ) { sumOfPast = getAfeTableWidgetNumValue(this,'.jsID_E_0_2'); };
     if (currentMonth >= 3 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_3'); };
     if (currentMonth >= 4 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_4'); };
     if (currentMonth >= 5 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_5'); };
     if (currentMonth >= 6 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_6'); };
     if (currentMonth >= 7 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_7'); };
     if (currentMonth >= 8 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_8'); };
     if (currentMonth >= 9 ) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_9'); };
     if (currentMonth >= 10) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_10'); };
     if (currentMonth >= 11) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_11'); };
     if (currentMonth == 12) { sumOfPast = sumOfPast + getAfeTableWidgetNumValue(this,'.jsID_E_0_12'); };
    
    // change values of future months and current only
    // toFixed(2) rounds the value to 2 decimal places, but the result is string. The '+' in the begin convert this string into English number
    var calcValueNum = + (((myValue-sumOfPast) / months).toFixed(2));
     if (currentMonth == 1 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_2', calcValueNum); }
     if (currentMonth == 1 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_17', calcValueNum * VK); }
     if (currentMonth <= 2 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_3', calcValueNum); }
     if (currentMonth <= 2 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_18', calcValueNum * VK); }
     if (currentMonth <= 3 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_4', calcValueNum); }
     if (currentMonth <= 3 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_19', calcValueNum * VK); }
     if (currentMonth <= 4 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_5', calcValueNum); }
     if (currentMonth <= 4 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_20', calcValueNum * VK); }
     if (currentMonth <= 5 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_6', calcValueNum); }
     if (currentMonth <= 5 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_21', calcValueNum * VK); }
     if (currentMonth <= 6 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_7', calcValueNum); }
     if (currentMonth <= 6 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_22', calcValueNum * VK); }
     if (currentMonth <= 7 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_8', calcValueNum); }
     if (currentMonth <= 7 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_23', calcValueNum * VK); }
     if (currentMonth <= 8 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_9', calcValueNum); }
     if (currentMonth <= 8 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_24', calcValueNum * VK); }
     if (currentMonth <= 9 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_10', calcValueNum); }
     if (currentMonth <= 9 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_25', calcValueNum * VK); }
     if (currentMonth <= 10) { setAfeTableWidgetNumValue(this,'.jsID_E_0_11', calcValueNum); }
     if (currentMonth <= 10 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_26', calcValueNum * VK); }
     if (currentMonth <= 11) { setAfeTableWidgetNumValue(this,'.jsID_E_0_12', calcValueNum); }
     if (currentMonth <= 11 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_27', calcValueNum * VK); }
     if (currentMonth <= 12) { setAfeTableWidgetNumValue(this,'.jsID_E_0_13', calcValueNum); }
     if (currentMonth <= 12 ) { setAfeTableWidgetNumValue(this,'.jsID_E_0_28', calcValueNum * VK); }
    
    // Total TU
     {setAfeTableWidgetNumValue(this,'.jsID_E_0_14', myValue ); }
    // YTD TU
     {setAfeTableWidgetNumValue(this,'.jsID_E_0_15', sumOfPast/(currentMonth-1)); }
    // YTG TU
     {setAfeTableWidgetNumValue(this,'.jsID_E_0_16', (myValue-sumOfPast)/months); }
    // Total Sales
     {setAfeTableWidgetNumValue(this,'.jsID_E_0_29', myValue * VK); }
    // YTD Sales
     {setAfeTableWidgetNumValue(this,'.jsID_E_0_30', (sumOfPast/(currentMonth-1) )* VK ); }
    // YTG Sales
     {setAfeTableWidgetNumValue(this,'.jsID_E_0_31', ((myValue-sumOfPast)/months) * VK ); }
    
     // because the particular values may be rounded, recalculate the SUM in order to reflect the sum of rounded values
     calculateYearSum(this);
    })
    
    //-------------------------------------------------------------------------------------------
    
    // Change on month
    $(document).on('change', '.jsID_E_0_2', function(){ 
       var RecalcSM = getAfeTableWidgetNumValue(this, '.jsID_E_0_2');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_17', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_3', function(){ 
       var RecalcSM = getAfeTableWidgetNumValue(this, '.jsID_E_0_3');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_18', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_4', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_4');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_19', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_5', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_5');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_20', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_6', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_6');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_21', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_7', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_7');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_22', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_8', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_8');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_23', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_9', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_9');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_24', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_10', function(){
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_10');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_25', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_11', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_11');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_26', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_12', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_12');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_27', RecalcSm * VK);
       calculateYearSum(this);})
    $(document).on('change', '.jsID_E_0_13', function(){ 
       var RecalcSm = getAfeTableWidgetNumValue(this, '.jsID_E_0_13');
       var VK               = getAfeTableWidgetNumValue(this, '.jsID_E_0_32');
       setAfeTableWidgetNumValue(this,'.jsID_E_0_28', RecalcSm * VK);
       calculateYearSum(this);})
    
    // make a sum of all months of the current product
    function calculateYearSum(elem) {
    
     var VK          = getAfeTableWidgetNumValue(elem, '.jsID_E_0_32');
     var currentDate = new Date();
     var currentMonth = currentDate.getMonth() +2;
     var months = 13 - currentMonth;
     var sumOfPastM = 0;
     if (currentMonth >= 2 ) { sumOfPastM = getAfeTableWidgetNumValue(this,'.jsID_E_0_2'); };
     if (currentMonth >= 3 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_3'); };
     if (currentMonth >= 4 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_4'); };
     if (currentMonth >= 5 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_5'); };
     if (currentMonth >= 6 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_6'); };
     if (currentMonth >= 7 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_7'); };
     if (currentMonth >= 8 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_8'); };
     if (currentMonth >= 9 ) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_9'); };
     if (currentMonth >= 10) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_10'); };
     if (currentMonth >= 11) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_11'); };
     if (currentMonth == 12) { sumOfPastM = sumOfPastM + getAfeTableWidgetNumValue(this,'.jsID_E_0_12'); };
    
     var yearSum = getAfeTableWidgetNumValue(elem,'.jsID_E_0_2');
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
    
    // recalculate all month sums of all products
     calculateColumnSums();
    
    // set sum of year of current product
     setAfeTableWidgetNumValue(elem, '.jsID_E_0_14', yearSum);
    // recalculate Total Sales
     setAfeTableWidgetNumValue(elem, '.jsID_E_0_29', yearSum * VK);
    
    // Recalc YTD TU
     {setAfeTableWidgetNumValue(elem,'.jsID_E_0_15', sumOfPastM/(currentMonth-1)); }
    
    
    
    // Recalc YTG TU
     {setAfeTableWidgetNumValue(elem,'.jsID_E_0_16', (yearSum-sumOfPastM)/months); }
    //  Recalc YTD Sales
     {setAfeTableWidgetNumValue(elem,'.jsID_E_0_30', (sumOfPastM/(currentMonth-1) )* VK ); }
    //  Recalc YTG Sales
     {setAfeTableWidgetNumValue(elem,'.jsID_E_0_31', ((yearSum-sumOfPastM)/months) * VK ); }
    
    }
    
    //-------------------------------------------------------------------------------------------
    
    // recalc all month sums
    function calculateColumnSums() {
    var m; 
    
    m = getAfeTableColumnFunction('.jsID_E_0_2', 'sum'); setAfeWidgetNumValue('.jsID_C_0_3', m);
    m = getAfeTableColumnFunction('.jsID_E_0_3', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_4', m);
    m = getAfeTableColumnFunction('.jsID_E_0_4', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_5', m);
    m = getAfeTableColumnFunction('.jsID_E_0_5', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_6', m);
    m = getAfeTableColumnFunction('.jsID_E_0_6', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_7', m);
    m = getAfeTableColumnFunction('.jsID_E_0_7', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_8', m);
    m = getAfeTableColumnFunction('.jsID_E_0_8', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_9', m);
    m = getAfeTableColumnFunction('.jsID_E_0_9', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_10', m);
    m = getAfeTableColumnFunction('.jsID_E_0_10', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_11', m);
    m = getAfeTableColumnFunction('.jsID_E_0_11', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_12', m);
    m = getAfeTableColumnFunction('.jsID_E_0_12', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_13', m);
    m = getAfeTableColumnFunction('.jsID_E_0_13', 'sum'); setAfeWidgetNumValue( '.jsID_C_0_14', m);
    
    // calc total sum and display it, value is the sum of all products
    setAfeWidgetNumValue( '.jsID_C_0_14',
     getAfeTableColumnFunction('.jsID_E_0_2', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_3', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_4', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_5', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_6', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_7', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_8', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_9', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_10', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_11', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_12', 'sum') +
     getAfeTableColumnFunction('.jsID_E_0_13', 'sum') );
    }
    
    
    
    
    
    