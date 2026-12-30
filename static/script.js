const carrinho = JSON.parse(
    localStorage.getItem('carrinho')) || [];

function salvarCarrinho() {
    localStorage.setItem('carrinho', JSON.stringify(carrinho));
}

function adicionarAoCarrinho(nome, preco) {
    // Função para adicionar item ao carrinho
    carrinho.push({
        nome: nome,
        preco: Number(preco)
    });

    salvarCarrinho();

    alert(nome + " foi adicionado ao carrinho!");
}

function removerItem(indice) {
    carrinho.splice(indice, 1);

    salvarCarrinho();

    location.reload();
}

function portfolio() {
    alert("Isso é um site para portfolio, quer um? chame no whatsapp!! numero: 12996170411")
}

const lista = document.getElementById("lista-carrinho");

if (lista) {
    let soma = 0;
    carrinho.forEach((item, indice) => {
        const card = document.createElement("div");
        card.classList.add("item-carrinho");
        card.innerHTML = `<h2>${item.nome}</h2><p>R$ ${item.preco.toFixed(2).replace('.', ',')}</p><button onclick="removerItem(${indice})">Remover</button>`;
        lista.appendChild(card);
        soma += item.preco;
    });

    const total = document.getElementById("total");

    total.textContent = `Total: R$ ${soma.toFixed(2).replace('.', ',')}`;
}