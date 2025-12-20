fetch("/equipos")
  .then(res => res.json())
  .then(data => {
    const lista = document.getElementById("lista");
    data.forEach(e => {
      const li = document.createElement("li");
      li.textContent = e.nombre + " - " + e.ciudad;
      lista.appendChild(li);
    });
  });
