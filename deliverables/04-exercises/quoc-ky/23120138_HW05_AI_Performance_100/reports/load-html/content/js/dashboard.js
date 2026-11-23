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
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [1.0, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [1.0, 500, 1500, "TX_E2E_Order_Workflow"], "isController": true}, {"data": [1.0, 500, 1500, "1. POST /api/login"], "isController": false}, {"data": [1.0, 500, 1500, "5. POST /api/checkout"], "isController": false}, {"data": [1.0, 500, 1500, "2. GET /api/products"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/1"], "isController": false}, {"data": [1.0, 500, 1500, "4. POST /api/cart"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/4"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/5"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/2"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/3"], "isController": false}]}, function(index, item){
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
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 1005, 0, 0.0, 3.9592039800994985, 1, 20, 2.0, 12.0, 13.0, 14.93999999999994, 11.622528044408465, 6.7726817284896494, 3.4033660518098765], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["TX_E2E_Order_Workflow", 201, 0, 0.0, 19.79601990049751, 11, 37, 20.0, 24.0, 26.0, 34.87999999999994, 2.5504701239706122, 7.4310521521970845, 3.7342062772018427], "isController": true}, {"data": ["1. POST /api/login", 201, 0, 0.0, 2.4626865671641793, 1, 16, 2.0, 3.0, 4.0, 5.0, 2.552607850856584, 1.685566494799538, 0.6629805585893349], "isController": false}, {"data": ["5. POST /api/checkout", 201, 0, 0.0, 11.059701492537316, 4, 20, 12.0, 14.0, 14.0, 18.93999999999997, 2.607172968415591, 0.7994651485180622, 1.155585235748103], "isController": false}, {"data": ["2. GET /api/products", 201, 0, 0.0, 2.1691542288557217, 1, 13, 2.0, 3.0, 3.8999999999999773, 8.0, 2.5668858948981548, 3.103324939339761, 0.47878438078666746], "isController": false}, {"data": ["3. GET /api/products/1", 41, 0, 0.0, 1.8292682926829267, 1, 5, 2.0, 3.0, 3.0, 5.0, 0.5272294734134894, 0.23220751221629268, 0.09937039879765962], "isController": false}, {"data": ["4. POST /api/cart", 201, 0, 0.0, 1.9402985074626875, 1, 7, 2.0, 3.0, 3.0, 6.0, 2.613648184749818, 0.7504028967934048, 1.009299134310309], "isController": false}, {"data": ["3. GET /api/products/4", 40, 0, 0.0, 2.275000000000001, 1, 7, 2.0, 3.0, 4.8999999999999915, 7.0, 0.5605224068832152, 0.2523445601300412, 0.10564533645357474], "isController": false}, {"data": ["3. GET /api/products/5", 40, 0, 0.0, 2.15, 1, 6, 2.0, 3.0, 3.0, 6.0, 0.5699304684828451, 0.25991946170067254, 0.10741853556366124], "isController": false}, {"data": ["3. GET /api/products/2", 40, 0, 0.0, 2.1500000000000004, 1, 5, 2.0, 3.0, 3.9499999999999957, 5.0, 0.5286599791179308, 0.24780936521153007, 0.0996400155954694], "isController": false}, {"data": ["3. GET /api/products/3", 40, 0, 0.0, 2.425000000000001, 1, 10, 2.0, 3.0, 5.949999999999996, 10.0, 0.5425273637239079, 0.23735572162920968, 0.10225369257686935], "isController": false}]}, function(index, item){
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
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 1005, 0, "", "", "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
