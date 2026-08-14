class ServerTable {
    constructor(options) {
        this.url = options.url;
        this.table = document.querySelector(options.table);
        this.tbody = this.table.querySelector("tbody");
        this.searchInput = document.querySelector(options.search);
        this.pageSize = document.querySelector(options.pageSize);
        this.info = document.querySelector(options.info);
        this.pagination = document.querySelector(options.pagination);

        this.start = 0;
        this.order = "id";
        this.direction = "desc";
        this.total = 0;
        this.filtered = 0;
        this.debounceTimer = null;

        this.bindEvents();
        this.load();
    }

    bindEvents() {
        this.searchInput.addEventListener("input", () => {
            clearTimeout(this.debounceTimer);
            this.debounceTimer = setTimeout(() => {
                this.start = 0;
                this.load();
            }, 300);
        });

        this.pageSize.addEventListener("change", () => {
            this.start = 0;
            this.load();
        });

        document.querySelectorAll(".sort-btn").forEach((button) => {
            button.addEventListener("click", () => {
                const requested = button.dataset.order;
                if (this.order === requested) {
                    this.direction = this.direction === "asc" ? "desc" : "asc";
                } else {
                    this.order = requested;
                    this.direction = "asc";
                }
                this.start = 0;
                this.load();
            });
        });
    }

    async load() {
        this.table.classList.add("table-loading");

        const params = new URLSearchParams({
            start: this.start,
            length: this.pageSize.value,
            search: this.searchInput.value,
            order: this.order,
            direction: this.direction,
        });

        try {
            const response = await fetch(`${this.url}?${params}`, {
                headers: {"X-Requested-With": "XMLHttpRequest"},
            });

            if (!response.ok) {
                throw new Error("No se pudieron cargar los registros.");
            }

            const payload = await response.json();
            this.total = payload.recordsTotal;
            this.filtered = payload.recordsFiltered;
            this.render(payload.data);
            this.renderPagination();
            this.renderInfo();
        } catch (error) {
            this.tbody.innerHTML = `
                <tr>
                    <td colspan="6" class="text-center text-danger py-4">
                        ${this.escape(error.message)}
                    </td>
                </tr>`;
        } finally {
            this.table.classList.remove("table-loading");
        }
    }

    render(rows) {
        if (!rows.length) {
            this.tbody.innerHTML = `
                <tr>
                    <td colspan="6" class="text-center py-4 text-secondary">
                        No se encontraron registros.
                    </td>
                </tr>`;
            return;
        }

        this.tbody.innerHTML = rows.map((row) => `
            <tr>
                <td>${this.escape(row.id)}</td>
                <td>${this.escape(row.nombre)}</td>
                <td>${this.escape(row.categoria)}</td>
                <td>${this.escape(row.valor)}</td>
                <td>
                    <span class="badge text-bg-${row.activo ? "success" : "secondary"}">
                        ${row.activo ? "Activo" : "Inactivo"}
                    </span>
                </td>
                <td>${this.escape(row.creado_en)}</td>
            </tr>
        `).join("");
    }

    renderPagination() {
        const size = Number(this.pageSize.value);
        const pages = Math.ceil(this.filtered / size);
        const current = Math.floor(this.start / size) + 1;

        this.pagination.innerHTML = "";

        if (pages <= 1) return;

        const addButton = (label, page, disabled = false, active = false) => {
            const li = document.createElement("li");
            li.className = `page-item ${disabled ? "disabled" : ""} ${active ? "active" : ""}`;

            const button = document.createElement("button");
            button.className = "page-link";
            button.type = "button";
            button.textContent = label;
            button.disabled = disabled;

            if (!disabled) {
                button.addEventListener("click", () => {
                    this.start = (page - 1) * size;
                    this.load();
                });
            }

            li.appendChild(button);
            this.pagination.appendChild(li);
        };

        addButton("Anterior", current - 1, current === 1);

        const first = Math.max(1, current - 2);
        const last = Math.min(pages, current + 2);

        for (let page = first; page <= last; page++) {
            addButton(String(page), page, false, page === current);
        }

        addButton("Siguiente", current + 1, current === pages);
    }

    renderInfo() {
        const size = Number(this.pageSize.value);

        if (!this.filtered) {
            this.info.textContent = `0 registros de ${this.total}.`;
            return;
        }

        const from = this.start + 1;
        const to = Math.min(this.start + size, this.filtered);

        this.info.textContent =
            `Mostrando ${from}-${to} de ${this.filtered} registros` +
            (this.filtered !== this.total ? ` (${this.total} totales)` : ".");
    }

    escape(value) {
        const div = document.createElement("div");
        div.textContent = value ?? "";
        return div.innerHTML;
    }
}
