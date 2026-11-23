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
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.9863305521036748, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [0.9214285714285714, 500, 1500, "TX_E2E_Order_Workflow"], "isController": true}, {"data": [1.0, 500, 1500, "1. POST /api/login"], "isController": false}, {"data": [1.0, 500, 1500, "5. POST /api/checkout"], "isController": false}, {"data": [1.0, 500, 1500, "2. GET /api/products"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/1"], "isController": false}, {"data": [1.0, 500, 1500, "4. POST /api/cart"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/4"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/5"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/2"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/3"], "isController": false}]}, function(index, item){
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
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 9506, 0, 0.0, 68.62244897959197, 0, 8327, 2.0, 9.0, 13.0, 3616.62000000001, 37.38560343573145, 23.15753459549729, 11.065502510382705], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["TX_E2E_Order_Workflow", 1960, 0, 0.0, 332.0214285714288, 1, 8327, 19.0, 32.0, 3523.949999999978, 6067.159999999994, 7.704765948079312, 21.655542542297592, 10.594709625404892], "isController": true}, {"data": ["1. POST /api/login", 1960, 0, 0.0, 3.1209183673469396, 0, 20, 2.0, 7.0, 8.0, 13.0, 7.730840531692502, 5.104564178795409, 2.0078984735534258], "isController": false}, {"data": ["5. POST /api/checkout", 1761, 0, 0.0, 9.173197047132296, 3, 47, 9.0, 15.0, 16.0, 18.0, 7.168852739307784, 2.2052623172675316, 3.1770582082549685], "isController": false}, {"data": ["2. GET /api/products", 1914, 0, 0.0, 2.6875653082549578, 0, 30, 2.0, 4.0, 7.0, 12.0, 7.589245000971455, 9.175278624221349, 1.4155720656108866], "isController": false}, {"data": ["3. GET /api/products/1", 374, 0, 0.0, 2.582887700534758, 0, 16, 2.0, 4.0, 6.25, 11.5, 1.4900873334608276, 0.6562786986238606, 0.280846538435488], "isController": false}, {"data": ["4. POST /api/cart", 1805, 0, 0.0, 1.8576177285318574, 0, 13, 2.0, 3.0, 3.0, 5.0, 7.275585473013825, 2.088888797916079, 2.8093422812789712], "isController": false}, {"data": ["3. GET /api/products/4", 372, 0, 0.0, 2.7688172043010764, 0, 17, 2.0, 5.699999999999989, 8.0, 12.269999999999982, 1.5197257957112684, 0.6841734295145456, 0.2864326939182371], "isController": false}, {"data": ["3. GET /api/products/5", 375, 0, 0.0, 2.615999999999999, 0, 27, 2.0, 4.0, 6.0, 14.0, 1.5270781497513917, 0.6964311483729491, 0.2878184403340025], "isController": false}, {"data": ["3. GET /api/products/2", 373, 0, 0.0, 2.619302949061664, 0, 16, 2.0, 4.600000000000023, 7.0, 11.259999999999991, 1.5103538196159734, 0.7079783529449876, 0.28466629607996374], "isController": false}, {"data": ["3. GET /api/products/3", 372, 0, 0.0, 2.8091397849462334, 0, 16, 2.0, 5.0, 8.0, 13.539999999999964, 1.5061277536428452, 0.6589308922187448, 0.2838697816924503], "isController": false}]}, function(index, item){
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
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 9506, 0, "", "", "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
