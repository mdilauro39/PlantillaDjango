document.addEventListener("DOMContentLoaded", () => {
    new ServerTable({
        url: "/registros/data/",
        table: "#registros-table",
        search: "#table-search",
        pageSize: "#page-size",
        info: "#table-info",
        pagination: "#table-pagination",
    });
});
