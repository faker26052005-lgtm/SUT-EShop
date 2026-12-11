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

    var data = {"OkPercent": 99.7319873140662, "KoPercent": 0.26801268593380084};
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
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.7006668336963016, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [0.7623448461953589, 500, 1500, "04 - Transactional: POST /api/categories"], "isController": false}, {"data": [0.7716451655805293, 500, 1500, "03 - Read: GET /api/admin/users"], "isController": false}, {"data": [0.771101761767026, 500, 1500, "02 - Read: GET /api/admin/orders"], "isController": false}, {"data": [0.8341666666666666, 500, 1500, "01 - Auth: POST /api/login"], "isController": false}, {"data": [0.7632226322263223, 500, 1500, "05 - Transactional: POST /api/products"], "isController": false}, {"data": [0.7649750415973378, 500, 1500, "06 - Cleanup: DELETE /api/products/:id"], "isController": false}, {"data": [0.2813159004639393, 500, 1500, "E2E Admin Workflow"], "isController": true}, {"data": [0.7646314012380416, 500, 1500, "07 - Cleanup: DELETE /api/categories/:id"], "isController": false}]}, function(index, item){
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
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 44774, 120, 0.26801268593380084, 500.9507080001796, 0, 2544, 722.0, 1588.0, 1717.0, 1930.9800000000032, 369.29446891341286, 122.2917591341078, 135.82680165237707], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["04 - Transactional: POST /api/categories", 7412, 29, 0.3912574203993524, 505.29843497031897, 3, 2432, 437.0, 1255.6999999999998, 1572.0, 1826.4799999999996, 61.70547540355814, 18.499590770402683, 24.646156558808347], "isController": false}, {"data": ["03 - Read: GET /api/admin/users", 7519, 13, 0.1728953318260407, 498.55964888948057, 0, 2058, 432.0, 1233.0, 1559.0, 1826.0, 62.46417385958645, 32.513090495273026, 19.703054840475023], "isController": false}, {"data": ["02 - Read: GET /api/admin/orders", 7606, 20, 0.2629503023928478, 494.337891138575, 1, 2169, 429.5, 1194.9000000000005, 1561.0, 1819.7200000000012, 62.990691357206735, 16.424330656615428, 19.930648437241196], "isController": false}, {"data": ["01 - Auth: POST /api/login", 600, 0, 0.0, 370.1866666666667, 2, 1227, 387.5, 753.8999999999997, 959.8499999999998, 1140.99, 6.246746486205101, 3.9042165538781886, 1.3969774856845394], "isController": false}, {"data": ["05 - Transactional: POST /api/products", 7317, 14, 0.19133524668580018, 505.7848845155103, 3, 2039, 433.0, 1277.1999999999998, 1575.0, 1825.0, 61.062522949561036, 18.247199240786795, 31.115423969669024], "isController": false}, {"data": ["06 - Cleanup: DELETE /api/products/:id", 7212, 21, 0.2911813643926789, 505.8857459789244, 3, 2544, 433.0, 1291.199999999999, 1585.699999999999, 1830.7399999999998, 60.34489971802231, 17.443447574740823, 20.448906447415762], "isController": false}, {"data": ["E2E Admin Workflow", 7113, 30, 0.42176296921130324, 2819.21327147476, 21, 10163, 2776.0, 6663.200000000003, 8573.3, 9612.0, 59.22712474083449, 119.13541274188782, 132.61757293063107], "isController": true}, {"data": ["07 - Cleanup: DELETE /api/categories/:id", 7108, 23, 0.3235790658413056, 507.0769555430501, 3, 2457, 438.0, 1283.0, 1567.0, 1847.6399999999994, 59.61686852081726, 17.2912206549636, 20.318639759536353], "isController": false}]}, function(index, item){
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
    createTable($("#errorsTable"), {"supportsControllersDiscrimination": false, "titles": ["Type of error", "Number of errors", "% in errors", "% in all samples"], "items": [{"data": ["The operation lasted too long: It took 2,006 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,013 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,028 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,035 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,044 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,057 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,018 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,107 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,003 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,025 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,047 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,032 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,076 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,034 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,023 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,012 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,019 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, 2.5, 0.006700317148345022], "isController": false}, {"data": ["The operation lasted too long: It took 2,008 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,001 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, 2.5, 0.006700317148345022], "isController": false}, {"data": ["The operation lasted too long: It took 2,362 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,060 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,022 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,011 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,009 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,056 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,021 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,017 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, 2.5, 0.006700317148345022], "isController": false}, {"data": ["The operation lasted too long: It took 2,169 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,002 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 5, 4.166666666666667, 0.011167195247241702], "isController": false}, {"data": ["The operation lasted too long: It took 2,024 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,039 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,046 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, 2.5, 0.006700317148345022], "isController": false}, {"data": ["The operation lasted too long: It took 2,040 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,062 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,055 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,176 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,007 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,457 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,014 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,043 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 5, 4.166666666666667, 0.011167195247241702], "isController": false}, {"data": ["The operation lasted too long: It took 2,065 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,058 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,432 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,105 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,037 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, 2.5, 0.006700317148345022], "isController": false}, {"data": ["The operation lasted too long: It took 2,004 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,020 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, 3.3333333333333335, 0.008933756197793363], "isController": false}, {"data": ["The operation lasted too long: It took 2,048 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, 2.5, 0.006700317148345022], "isController": false}, {"data": ["The operation lasted too long: It took 2,042 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,064 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,053 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, 2.5, 0.006700317148345022], "isController": false}, {"data": ["The operation lasted too long: It took 2,174 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,049 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,030 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,016 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, 1.6666666666666667, 0.004466878098896681], "isController": false}, {"data": ["The operation lasted too long: It took 2,096 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,085 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,544 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,063 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}, {"data": ["The operation lasted too long: It took 2,052 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, 0.8333333333333334, 0.0022334390494483406], "isController": false}]}, function(index, item){
        switch(index){
            case 2:
            case 3:
                item = item.toFixed(2) + '%';
                break;
        }
        return item;
    }, [[1, 1]]);

        // Create top5 errors by sampler
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 44774, 120, "The operation lasted too long: It took 2,002 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 5, "The operation lasted too long: It took 2,043 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 5, "The operation lasted too long: It took 2,006 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, "The operation lasted too long: It took 2,003 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4, "The operation lasted too long: It took 2,008 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 4], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": ["04 - Transactional: POST /api/categories", 7412, 29, "The operation lasted too long: It took 2,011 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 3, "The operation lasted too long: It took 2,001 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,058 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,056 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,432 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1], "isController": false}, {"data": ["03 - Read: GET /api/admin/users", 7519, 13, "The operation lasted too long: It took 2,058 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,022 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,017 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,008 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,006 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1], "isController": false}, {"data": ["02 - Read: GET /api/admin/orders", 7606, 20, "The operation lasted too long: It took 2,006 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,008 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,037 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,017 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,169 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1], "isController": false}, {"data": [], "isController": false}, {"data": ["05 - Transactional: POST /api/products", 7317, 14, "The operation lasted too long: It took 2,003 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,002 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,012 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,019 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,007 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1], "isController": false}, {"data": ["06 - Cleanup: DELETE /api/products/:id", 7212, 21, "The operation lasted too long: It took 2,043 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,034 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,021 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,019 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,105 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1], "isController": false}, {"data": [], "isController": false}, {"data": ["07 - Cleanup: DELETE /api/categories/:id", 7108, 23, "The operation lasted too long: It took 2,013 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,009 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,003 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 2, "The operation lasted too long: It took 2,023 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1, "The operation lasted too long: It took 2,017 milliseconds, but should not have lasted longer than 2,000 milliseconds.", 1], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
