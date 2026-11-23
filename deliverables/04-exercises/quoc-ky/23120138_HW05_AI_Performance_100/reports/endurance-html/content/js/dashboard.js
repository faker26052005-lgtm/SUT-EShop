/*
   Licensed to the Apache Software Foundation (ASF) under one or more
   contributor license agreements.  See the NOTICE file distributed with
   this work for additional information regarding copyright ownership.
   The ASF licenses this file to You under the Apache License, Version 2.0
   (the "License"); you may not use this file except in compliance with
   the License.  You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
*/
var showControllersOnly = false;
var seriesFilter = "";
var filtersOnlySampleSeries = true;

/*
 * Add header in statistics table to group metrics by category
 * format
 *
 */
function summaryTableHeader(header) {
    var newRow = header.insertRow(-1);
    newRow.className = "tablesorter-no-sort";
    var cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 1;
    cell.innerHTML = "Requests";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 3;
    cell.innerHTML = "Executions";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 7;
    cell.innerHTML = "Response Times (ms)";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 1;
    cell.innerHTML = "Throughput";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 2;
    cell.innerHTML = "Network (KB/sec)";
    newRow.appendChild(cell);
}

/*
 * Populates the table identified by id parameter with the specified data and
 * format
 *
 */
function createTable(table, info, formatter, defaultSorts, seriesIndex, headerCreator) {
    var tableRef = table[0];

    // Create header and populate it with data.titles array
    var header = tableRef.createTHead();

    // Call callback is available
    if(headerCreator) {
        headerCreator(header);
    }

    var newRow = header.insertRow(-1);
    for (var index = 0; index < info.titles.length; index++) {
        var cell = document.createElement('th');
        cell.innerHTML = info.titles[index];
        newRow.appendChild(cell);
    }

    var tBody;

    // Create overall body if defined
    if(info.overall){
        tBody = document.createElement('tbody');
        tBody.className = "tablesorter-no-sort";
        tableRef.appendChild(tBody);
        var newRow = tBody.insertRow(-1);
        var data = info.overall.data;
        for(var index=0;index < data.length; index++){
            var cell = newRow.insertCell(-1);
            cell.innerHTML = formatter ? formatter(index, data[index]): data[index];
        }
    }

    // Create regular body
    tBody = document.createElement('tbody');
    tableRef.appendChild(tBody);

    var regexp;
    if(seriesFilter) {
        regexp = new RegExp(seriesFilter, 'i');
    }
    // Populate body with data.items array
    for(var index=0; index < info.items.length; index++){
        var item = info.items[index];
        if((!regexp || filtersOnlySampleSeries && !info.supportsControllersDiscrimination || regexp.test(item.data[seriesIndex]))
                &&
                (!showControllersOnly || !info.supportsControllersDiscrimination || item.isController)){
            if(item.data.length > 0) {
                var newRow = tBody.insertRow(-1);
                for(var col=0; col < item.data.length; col++){
                    var cell = newRow.insertCell(-1);
                    cell.innerHTML = formatter ? formatter(col, item.data[col]) : item.data[col];
                }
            }
        }
    }

    // Add support of columns sort
    table.tablesorter({sortList : defaultSorts});
}

$(document).ready(function() {

    // Customize table sorter default options
    $.extend( $.tablesorter.defaults, {
        theme: 'blue',
        cssInfoBlock: "tablesorter-no-sort",
        widthFixed: true,
        widgets: ['zebra']
    });

    var data = {"OkPercent": 100.0, "KoPercent": 0.0};
    var dataset = [
        {
            "label" : "FAIL",
            "data" : data.KoPercent,
            "color" : "#FF6347"
        },
        {
            "label" : "PASS",
            "data" : data.OkPercent,
            "color" : "#9ACD32"
        }];
    $.plot($("#flot-requests-summary"), dataset, {
        series : {
            pie : {
                show : true,
                radius : 1,
                label : {
                    show : true,
                    radius : 3 / 4,
                    formatter : function(label, series) {
                        return '<div style="font-size:8pt;text-align:center;padding:2px;color:white;">'
                            + label
                            + '<br/>'
                            + Math.round10(series.percent, -2)
                            + '%</div>';
                    },
                    background : {
                        opacity : 0.5,
                        color : '#000'
                    }
                }
            }
        },
        legend : {
            show : true
        }
    });

    // Creates APDEX table
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.9986601791128975, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [0.9920100925147183, 500, 1500, "TX_E2E_Order_Workflow"], "isController": true}, {"data": [1.0, 500, 1500, "1. POST /api/login"], "isController": false}, {"data": [1.0, 500, 1500, "5. POST /api/checkout"], "isController": false}, {"data": [1.0, 500, 1500, "2. GET /api/products"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/1"], "isController": false}, {"data": [1.0, 500, 1500, "4. POST /api/cart"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/4"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/5"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/2"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/3"], "isController": false}]}, function(index, item){
        switch(index){
            case 0:
                item = item.toFixed(3);
                break;
            case 1:
            case 2:
                item = formatDuration(item);
                break;
        }
        return item;
    }, [[0, 0]], 3);

    // Create statistics table
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 11833, 0, 0.0, 9.382236119327313, 0, 6685, 2.0, 11.0, 13.0, 27.0, 17.933135305528612, 10.517810780833232, 5.255126953125], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["TX_E2E_Order_Workflow", 2378, 0, 0.0, 46.63793103448272, 1, 6685, 17.0, 25.09999999999991, 35.0, 156.7200000000048, 3.6036636742215298, 10.443904724163641, 5.232095598430936], "isController": true}, {"data": ["1. POST /api/login", 2378, 0, 0.0, 2.082842724978976, 0, 62, 2.0, 3.0, 4.0, 8.210000000000036, 3.604204399918155, 2.379876825405246, 0.9361063168304827], "isController": false}, {"data": ["5. POST /api/checkout", 2348, 0, 0.0, 11.991908006814311, 3, 322, 11.0, 16.0, 24.0, 40.50999999999976, 3.6008624893799093, 1.1076871915572963, 1.5958411418476044], "isController": false}, {"data": ["2. GET /api/products", 2367, 0, 0.0, 1.775665399239546, 0, 64, 2.0, 2.0, 3.0, 10.0, 3.5978713734383763, 4.349770273746787, 0.6710873362565721], "isController": false}, {"data": ["3. GET /api/products/1", 472, 0, 0.0, 1.7182203389830515, 0, 27, 1.0, 2.0, 2.0, 10.539999999999964, 0.7200148884434558, 0.3171159323124986, 0.13570593112264354], "isController": false}, {"data": ["4. POST /api/cart", 2353, 0, 0.0, 1.3000424989375243, 0, 10, 1.0, 2.0, 2.0, 3.0, 3.6009978115482912, 1.0338802310499977, 1.390528872641293], "isController": false}, {"data": ["3. GET /api/products/4", 471, 0, 0.0, 1.8174097664543525, 0, 43, 1.0, 2.0, 3.0, 11.839999999999918, 0.7252848783492454, 0.32651985245996307, 0.13669920070449645], "isController": false}, {"data": ["3. GET /api/products/5", 471, 0, 0.0, 1.7133757961783433, 0, 23, 2.0, 2.0, 3.0, 9.11999999999989, 0.7267800711040885, 0.3314514582086029, 0.1369810094952042], "isController": false}, {"data": ["3. GET /api/products/2", 472, 0, 0.0, 2.2097457627118633, 0, 274, 1.0, 2.0, 2.0, 10.269999999999982, 0.7223166777105622, 0.33858594267682607, 0.13613976445130713], "isController": false}, {"data": ["3. GET /api/products/3", 471, 0, 0.0, 1.738853503184712, 0, 25, 1.0, 2.0, 3.0, 10.559999999999945, 0.7246610940074681, 0.31703922862826733, 0.13658163197601697], "isController": false}]}, function(index, item){
        switch(index){
            // Errors pct
            case 3:
                item = item.toFixed(2) + '%';
                break;
            // Mean
            case 4:
            // Mean
            case 7:
            // Median
            case 8:
            // Percentile 1
            case 9:
            // Percentile 2
            case 10:
            // Percentile 3
            case 11:
            // Throughput
            case 12:
            // Kbytes/s
            case 13:
            // Sent Kbytes/s
                item = item.toFixed(2);
                break;
        }
        return item;
    }, [[0, 0]], 0, summaryTableHeader);

    // Create error table
    createTable($("#errorsTable"), {"supportsControllersDiscrimination": false, "titles": ["Type of error", "Number of errors", "% in errors", "% in all samples"], "items": []}, function(index, item){
        switch(index){
            case 2:
            case 3:
                item = item.toFixed(2) + '%';
                break;
        }
        return item;
    }, [[1, 1]]);

        // Create top5 errors by sampler
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 11833, 0, "", "", "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
