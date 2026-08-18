document.getElementById('create-db-python').addEventListener('click', createDatabasePython);
document.getElementById('create-tables-python').addEventListener('click', createTablesPython);
document.getElementById('delete-db-python').addEventListener('click', deleteDatabasePython);
const createRolePythonForm = document.getElementById('create-role-python-form')

async function loadRoles() {
    const res = await fetch('/crud-api.php?table=roles&op=read&lang=python');
    const roles = await res.json();
    console.log("it gets here")
    const tbody = document.getElementById('roles-table-body-python');
    tbody.innerHTML = '';

    const select = document.getElementById('user-roleid-python');
    select.innerHTML = '<option value="" disabled selected>Select a role</option>';

    roles.forEach(role => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td>${role.id}</td><td>${role.name}</td>`;
        tbody.appendChild(tr);

        const option = document.createElement('option');
        option.value = role.id;
        option.textContent = role.name;
        select.appendChild(option);
    });
}

loadRoles();

    async function createDatabasePython(){
        const res = await fetch('/structure-api.php?action=create_database&lang=python');
        const output = await res.text();
        document.getElementById('output').textContent = output;
    }

    async function createTablesPython(){
        const res = await fetch('/structure-api.php?action=create_tables&lang=python');
        const output = await res.text();
        document.getElementById('output').textContent = output;
    }

    async function deleteDatabasePython(){
        const res = await fetch('/structure-api.php?action=delete_database&lang=python');
        const output = await res.text();
        document.getElementById('output').textContent = output;
    }

    createRolePythonForm.addEventListener('submit', async function createRolePython(e){ 
        e.preventDefault()
        const id = (document.getElementById('role-id-python').value);
        const name = (document.getElementById('role-name-python').value);
        const res = await fetch('/crud-api.php?table=roles&op=create_role&lang=python', {
            method: 'POST',
            headers: {'Content-Type' : 'application/json'},
            body: JSON.stringify({id, name})
        });
        const output = await res.text();
        document.getElementById('output').textContent = output;
    });

