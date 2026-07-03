// ==========================
//  REAL-TIME SOCKET SETUP
// ==========================

var socket = io();

// Create Toast Container
if (!document.querySelector('.toast-container')) {
    let container = document.createElement('div');
    container.className = 'toast-container';
    document.body.appendChild(container);
}

function showToast(message) {
    let toast = document.createElement('div');
    toast.className = 'toast-alert';
    toast.innerHTML = "🚨 " + message;

    document.querySelector('.toast-container').appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 5000);
}

// ==========================
//  LIVE INTRUSION LISTENER
// ==========================

socket.on("new_intrusion", function(data){

    showToast("New Intrusion from " + data.source_ip +
              " | Threat Score: " + data.threat_score.toFixed(2));

    // Auto update dashboard counter
    let totalElement = document.querySelector("#totalIntrusions");
    if (totalElement) {
        let count = parseInt(totalElement.innerText);
        totalElement.innerText = count + 1;
    }

    // Refresh intrusion table if exists
    if ($.fn.DataTable.isDataTable('#intrusionTable')) {
        $('#intrusionTable').DataTable().ajax.reload(null, false);
    }
});

// ==========================
//  DATATABLE INITIALIZATION
// ==========================

$(document).ready(function(){
    if ($('#intrusionTable').length) {
        $('#intrusionTable').DataTable({
            pageLength: 10,
            order: [[0, "desc"]],
            responsive: true
        });
    }

    if ($('#userTable').length) {
        $('#userTable').DataTable({
            pageLength: 10
        });
    }

    if ($('#categoryTable').length) {
        $('#categoryTable').DataTable({
            pageLength: 10
        });
    }
});

// ==========================
//  LIVE DASHBOARD CHART UPDATE
// ==========================

if (typeof attackChart !== 'undefined') {
    socket.on("new_intrusion", function(data) {
        attackChart.data.labels.push('');
        attackChart.data.datasets[0].data.push(data.threat_score);

        if (attackChart.data.labels.length > 10) {
            attackChart.data.labels.shift();
            attackChart.data.datasets[0].data.shift();
        }

        attackChart.update();
    });
}