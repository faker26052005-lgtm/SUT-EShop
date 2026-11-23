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
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.9946548219528721, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [0.9685492801771871, 500, 1500, "TX_E2E_Order_Workflow"], "isController": true}, {"data": [1.0, 500, 1500, "1. POST /api/login"], "isController": false}, {"data": [1.0, 500, 1500, "5. POST /api/checkout"], "isController": false}, {"data": [1.0, 500, 1500, "2. GET /api/products"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/1"], "isController": false}, {"data": [1.0, 500, 1500, "4. POST /api/cart"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/4"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/5"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/2"], "isController": false}, {"data": [1.0, 500, 1500, "3. GET /api/products/3"], "isController": false}]}, function(index, item){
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
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 22251, 0, 0.0, 31.448653993078953, 0, 7084, 3.0, 15.0, 26.0, 97.0, 63.58863857842198, 37.97945141099706, 18.696351730104794], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["TX_E2E_Order_Workflow", 4515, 0, 0.0, 152.8863787375415, 1, 7084, 23.0, 67.0, 111.19999999999982, 4880.960000000006, 12.90070032373186, 36.95297979122438, 18.37197668855595], "isController": true}, {"data": ["1. POST /api/login", 4515, 0, 0.0, 5.9450719822812905, 0, 158, 3.0, 14.0, 23.0, 55.0, 12.906231866243987, 8.521885500606006, 3.3520817462574786], "isController": false}, {"data": ["5. POST /api/checkout", 4315, 0, 0.0, 13.636848203939719, 2, 196, 10.0, 23.0, 33.0, 70.84000000000015, 12.624784954416189, 3.881900796326963, 5.595130995858543], "isController": false}, {"data": ["2. GET /api/products", 4457, 0, 0.0, 4.700471168947737, 0, 153, 2.0, 9.0, 16.0, 52.0, 12.808685881132407, 15.485501094572188, 2.389120120406533], "isController": false}, {"data": ["3. GET /api/products/1", 881, 0, 0.0, 5.056753688989784, 0, 152, 2.0, 9.0, 18.0, 52.8799999999992, 2.548047027519486, 1.1222355560657113, 0.4802471448352157], "isController": false}, {"data": ["4. POST /api/cart", 4359, 0, 0.0, 2.433585684790087, 0, 77, 2.0, 4.0, 5.0, 15.0, 12.673279992557102, 3.638617497863074, 4.893874181571848], "isController": false}, {"data": ["3. GET /api/products/4", 880, 0, 0.0, 4.346590909090905, 0, 124, 2.0, 8.0, 16.949999999999932, 41.18999999999994, 2.558950365086612, 1.1520274592821562, 0.4823021684196446], "isController": false}, {"data": ["3. GET /api/products/5", 881, 0, 0.0, 4.452894438138475, 0, 150, 2.0, 9.0, 15.0, 41.53999999999985, 2.56620129387811, 1.170328129141677, 0.4836687985531984], "isController": false}, {"data": ["3. GET /api/products/2", 883, 0, 0.0, 4.588901472253679, 0, 113, 2.0, 9.600000000000023, 17.799999999999955, 38.0, 2.55254690991504, 1.1965063640226752, 0.481095267200784], "isController": false}, {"data": ["3. GET /api/products/3", 880, 0, 0.0, 4.568181818181813, 0, 159, 2.0, 9.0, 15.0, 43.329999999999586, 2.5498155729986123, 1.1155443131868927, 0.48058047420774624], "isController": false}]}, function(index, item){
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
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 22251, 0, "", "", "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
