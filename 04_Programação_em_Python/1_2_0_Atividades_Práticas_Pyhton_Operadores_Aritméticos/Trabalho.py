import tkinter as tk
from tkinter import ttk, messagebox

USUARIO_CORRETO = "admin123"
SENHA_CORRETA = "frete2026"
usuario_logado = ""

AEROPORTOS_DESTINO = {
    "Congonhas - SP": 102,
    "Guarulhos - SP": 112,
    "Campo de Marte - SP": 98,
    "Pinto Martins - CE": 2922,
    "Eduardo Gomes - AM": 6294
}

FATOR_OPERACIONAL = 0.26

def limpar_janela():
    for widget in janela.winfo_children():
        widget.destroy()

def sair_do_sistema():
    if messagebox.askyesno("Sair do Programa", "Deseja realmente encerrar o sistema FRETE?"):
        janela.destroy()

# ==========================================================
# 1. TELA INICIAL DE BOAS-VINDAS
# ==========================================================
def mostrar_tela_boas_vindas():
    limpar_janela()
    janela.configure(bg="#0f172a")

    container = tk.Frame(janela, bg="#0f172a")
    container.pack(expand=True)

    tk.Label(
        container,
        text=" TRANSPORTE AEREO DE CARGAS | ORIGEM: VIRACOPOS ",
        font=("Segoe UI", 9, "bold"),
        bg="#1e293b",
        fg="#38bdf8",
        padx=14,
        pady=5
    ).pack(pady=(0, 15))

    tk.Label(
        container,
        text="BEM-VINDO AO SOFTWARE",
        font=("Segoe UI", 13, "bold"),
        bg="#0f172a",
        fg="#94a3b8"
    ).pack()

    frame_logo = tk.Frame(container, bg="#0f172a")
    frame_logo.pack(pady=(5, 10))

    tk.Label(
        frame_logo,
        text="FRETE",
        font=("Segoe UI", 54, "bold"),
        bg="#0f172a",
        fg="#38bdf8"
    ).pack(side="left")

    tk.Label(
        frame_logo,
        text="AIR",
        font=("Segoe UI", 16, "bold"),
        bg="#0284c7",
        fg="white",
        padx=8,
        pady=2
    ).pack(side="left", anchor="n", pady=14, padx=(5, 0))

    tk.Label(
        container,
        text="Sistema Integrado de Cotacao Aerea e Calculo Operacional",
        font=("Segoe UI", 11),
        bg="#0f172a",
        fg="#cbd5e1"
    ).pack(pady=(0, 35))

    botoes_inicio = tk.Frame(container, bg="#0f172a")
    botoes_inicio.pack()

    tk.Button(
        botoes_inicio,
        text="Acessar Login ->",
        font=("Segoe UI", 12, "bold"),
        bg="#0284c7",
        fg="white",
        activebackground="#0369a1",
        activeforeground="white",
        relief="flat",
        padx=25,
        pady=10,
        cursor="hand2",
        command=mostrar_tela_login
    ).pack(side="left", padx=10)

    tk.Button(
        botoes_inicio,
        text="Sair",
        font=("Segoe UI", 11, "bold"),
        bg="#334155",
        fg="#e2e8f0",
        relief="flat",
        padx=20,
        pady=10,
        cursor="hand2",
        command=sair_do_sistema
    ).pack(side="left", padx=10)

# ==========================================================
# 2. TELA DE LOGIN
# ==========================================================
def mostrar_tela_login():
    limpar_janela()
    janela.configure(bg="#1e293b")

    frame_login = tk.Frame(janela, bg="#1e293b")
    frame_login.pack(expand=True)

    tk.Label(
        frame_login,
        text="FRETE",
        font=("Segoe UI", 34, "bold"),
        bg="#1e293b",
        fg="#38bdf8"
    ).pack(pady=(0, 5))

    tk.Label(
        frame_login,
        text="Digite usuario e senha (somente letras e numeros)",
        font=("Segoe UI", 10),
        bg="#1e293b",
        fg="#cbd5e1"
    ).pack(pady=(0, 20))

    tk.Label(
        frame_login,
        text="Usuario:",
        font=("Segoe UI", 10, "bold"),
        bg="#1e293b",
        fg="#e2e8f0",
        anchor="w"
    ).pack(fill="x")

    entrada_usuario = tk.Entry(
        frame_login,
        font=("Segoe UI", 11),
        width=30,
        relief="flat",
        bg="#334155",
        fg="white",
        insertbackground="white"
    )
    entrada_usuario.pack(pady=(4, 12), ipady=6)
    entrada_usuario.focus()

    tk.Label(
        frame_login,
        text="Senha:",
        font=("Segoe UI", 10, "bold"),
        bg="#1e293b",
        fg="#e2e8f0",
        anchor="w"
    ).pack(fill="x")

    entrada_senha = tk.Entry(
        frame_login,
        font=("Segoe UI", 11),
        width=30,
        show="*",
        relief="flat",
        bg="#334155",
        fg="white",
        insertbackground="white"
    )
    entrada_senha.pack(pady=(4, 20), ipady=6)

    def validar_login(event=None):
        global usuario_logado
        usuario = entrada_usuario.get().strip()
        senha = entrada_senha.get().strip()

        if not usuario or not senha:
            messagebox.showerror("Erro de Login", "Preencha usuario e senha.")
            return

        if not usuario.isalnum() or not senha.isalnum():
            messagebox.showerror(
                "Formato Invalido",
                "Usuario e senha devem conter apenas letras e numeros."
            )
            return

        if usuario == USUARIO_CORRETO and senha == SENHA_CORRETA:
            usuario_logado = usuario
            abrir_menu_principal()
        else:
            messagebox.showerror(
                "Erro de Autenticacao",
                "Login e senha nao coincidem!"
            )
            entrada_senha.delete(0, tk.END)
            entrada_senha.focus()

    janela.bind("<Return>", validar_login)

    tk.Button(
        frame_login,
        text="Entrar",
        font=("Segoe UI", 11, "bold"),
        bg="#0284c7",
        fg="white",
        activebackground="#0369a1",
        activeforeground="white",
        relief="flat",
        width=27,
        pady=8,
        cursor="hand2",
        command=validar_login
    ).pack(pady=(0, 10))

    tk.Button(
        frame_login,
        text="Sair do Programa",
        font=("Segoe UI", 9, "bold"),
        bg="#dc2626",
        fg="white",
        relief="flat",
        width=27,
        pady=5,
        cursor="hand2",
        command=sair_do_sistema
    ).pack()

# ==========================================================
# BARRA SUPERIOR DE MENU
# ==========================================================
def criar_barra_menu():
    janela.unbind("<Return>")
    limpar_janela()
    janela.configure(bg="#f4f6f9")

    topo = tk.Frame(janela, bg="#0f172a", height=55)
    topo.pack(fill="x")

    tk.Label(
        topo,
        text="FRETE",
        font=("Segoe UI", 14, "bold"),
        bg="#0f172a",
        fg="#38bdf8"
    ).pack(side="left", padx=(20, 25), pady=12)

    tk.Button(
        topo,
        text="Menu Principal",
        font=("Segoe UI", 10, "bold"),
        bg="#0f172a",
        fg="#e2e8f0",
        activebackground="#1e293b",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=abrir_menu_principal
    ).pack(side="left", padx=8)

    tk.Button(
        topo,
        text="Cotacao Frete",
        font=("Segoe UI", 10, "bold"),
        bg="#0f172a",
        fg="#e2e8f0",
        activebackground="#1e293b",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=abrir_cotacao_frete
    ).pack(side="left", padx=8)

    tk.Button(
        topo,
        text="Calculadora",
        font=("Segoe UI", 10, "bold"),
        bg="#0f172a",
        fg="#e2e8f0",
        activebackground="#1e293b",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=abrir_calculadora
    ).pack(side="left", padx=8)

    tk.Button(
        topo,
        text="Sair do Programa",
        font=("Segoe UI", 9, "bold"),
        bg="#dc2626",
        fg="white",
        relief="flat",
        padx=12,
        pady=4,
        cursor="hand2",
        command=sair_do_sistema
    ).pack(side="right", padx=15, pady=12)

    conteudo = tk.Frame(janela, bg="#f4f6f9")
    conteudo.pack(expand=True, fill="both", padx=30, pady=15)
    return conteudo

# ==========================================================
# 3. MENU PRINCIPAL
# ==========================================================
def abrir_menu_principal():
    conteudo = criar_barra_menu()

    tk.Label(
        conteudo,
        text=f"Menu Principal - Usuario: {usuario_logado}",
        font=("Segoe UI", 18, "bold"),
        bg="#f4f6f9",
        fg="#1e293b"
    ).pack(pady=(35, 10))

    tk.Label(
        conteudo,
        text="Selecione o programa que deseja acessar:",
        font=("Segoe UI", 11),
        bg="#f4f6f9",
        fg="#475569"
    ).pack(pady=(0, 35))

    frame_links = tk.Frame(conteudo, bg="#f4f6f9")
    frame_links.pack()

    tk.Button(
        frame_links,
        text="Menu Cotacao Frete",
        font=("Segoe UI", 12, "bold"),
        bg="#0284c7",
        fg="white",
        activebackground="#0369a1",
        activeforeground="white",
        relief="flat",
        width=24,
        height=3,
        cursor="hand2",
        command=abrir_cotacao_frete
    ).grid(row=0, column=0, padx=15, pady=10)

    tk.Button(
        frame_links,
        text="Menu Calculadora",
        font=("Segoe UI", 12, "bold"),
        bg="#0f766e",
        fg="white",
        activebackground="#115e59",
        activeforeground="white",
        relief="flat",
        width=24,
        height=3,
        cursor="hand2",
        command=abrir_calculadora
    ).grid(row=0, column=1, padx=15, pady=10)
# ==========================================================
# 4. MENU COTACAO FRETE (ORIGEM: VIRACOPOS)
# ==========================================================
def abrir_cotacao_frete():
    conteudo = criar_barra_menu()

    tk.Label(
        conteudo,
        text="Cotacao de Frete Aereo (Origem: Aeroporto de Viracopos)",
        font=("Segoe UI", 15, "bold"),
        bg="#f4f6f9",
        fg="#1e293b"
    ).pack(pady=(5, 15))

    form = tk.Frame(conteudo, bg="white", padx=25, pady=20, relief="groove", bd=1)
    form.pack()

    tk.Label(form, text="Aeroporto de Destino:", font=("Segoe UI", 10, "bold"), bg="white").grid(row=0, column=0, sticky="w", pady=6)
    combo_destino = ttk.Combobox(
        form,
        values=list(AEROPORTOS_DESTINO.keys()),
        state="readonly",
        font=("Segoe UI", 10),
        width=28
    )
    combo_destino.current(0)
    combo_destino.grid(row=0, column=1, padx=10, pady=6)

    tk.Label(form, text="Embalagem:", font=("Segoe UI", 10, "bold"), bg="white").grid(row=1, column=0, sticky="w", pady=6)
    combo_embalagem = ttk.Combobox(
        form,
        values=["Caixa de Papelao"],
        state="readonly",
        font=("Segoe UI", 10),
        width=28
    )
    combo_embalagem.current(0)
    combo_embalagem.grid(row=1, column=1, padx=10, pady=6)

    tk.Label(form, text="Altura - Y (metros):", font=("Segoe UI", 10, "bold"), bg="white").grid(row=2, column=0, sticky="w", pady=6)
    ent_altura = tk.Entry(form, font=("Segoe UI", 10), width=31)
    ent_altura.grid(row=2, column=1, padx=10, pady=6)

    tk.Label(form, text="Largura - X (metros):", font=("Segoe UI", 10, "bold"), bg="white").grid(row=3, column=0, sticky="w", pady=6)
    ent_largura = tk.Entry(form, font=("Segoe UI", 10), width=31)
    ent_largura.grid(row=3, column=1, padx=10, pady=6)

    tk.Label(form, text="Profundidade - Z (metros):", font=("Segoe UI", 10, "bold"), bg="white").grid(row=4, column=0, sticky="w", pady=6)
    ent_profundidade = tk.Entry(form, font=("Segoe UI", 10), width=31)
    ent_profundidade.grid(row=4, column=1, padx=10, pady=6)

    tk.Label(form, text="Peso Unitario - W (kg):", font=("Segoe UI", 10, "bold"), bg="white").grid(row=5, column=0, sticky="w", pady=6)
    ent_peso = tk.Entry(form, font=("Segoe UI", 10), width=31)
    ent_peso.grid(row=5, column=1, padx=10, pady=6)

    tk.Label(form, text="Total de Itens:", font=("Segoe UI", 10, "bold"), bg="white").grid(row=6, column=0, sticky="w", pady=6)
    ent_itens = tk.Entry(form, font=("Segoe UI", 10), width=31)
    ent_itens.insert(0, "1")
    ent_itens.grid(row=6, column=1, padx=10, pady=6)

    lbl_resultado = tk.Label(
        conteudo,
        text="",
        font=("Segoe UI", 11, "bold"),
        bg="#f4f6f9",
        fg="#0284c7",
        justify="center"
    )
    lbl_resultado.pack(pady=12)

    def calcular_cotacao():
        try:
            destino = combo_destino.get()
            distancia = AEROPORTOS_DESTINO[destino]

            y = float(ent_altura.get().replace(",", "."))
            x = float(ent_largura.get().replace(",", "."))
            z = float(ent_profundidade.get().replace(",", "."))
            w = float(ent_peso.get().replace(",", "."))
            total_itens = int(ent_itens.get())

            if y <= 0 or x <= 0 or z <= 0 or w <= 0 or total_itens <= 0:
                messagebox.showwarning("Valores Invalidos", "Todos os valores devem ser maiores que zero.")
                return

            custo_unitario = ((y * x * z) * (1 + FATOR_OPERACIONAL)) * (1 + (distancia * 9.8))
            custo_total = custo_unitario * total_itens
            peso_total = w * total_itens

            lbl_resultado.config(
                text=(
                    f"Origem: Viracopos -> Destino: {destino} ({distancia} km)\n"
                    f"Itens: {total_itens} | Peso Total: {peso_total:.2f} kg | Custo Unitario: R$ {custo_unitario:,.2f}\n"
                    f"CUSTO TOTAL DO FRETE: R$ {custo_total:,.2f}"
                )
            )
        except ValueError:
            messagebox.showerror("Erro de Preenchimento", "Preencha altura, largura, profundidade, peso e itens com numeros validos.")

    botoes_cotacao = tk.Frame(conteudo, bg="#f4f6f9")
    botoes_cotacao.pack()

    tk.Button(
        botoes_cotacao,
        text="Calcular Cotacao",
        font=("Segoe UI", 11, "bold"),
        bg="#0284c7",
        fg="white",
        relief="flat",
        padx=20,
        pady=8,
        cursor="hand2",
        command=calcular_cotacao
    ).pack(side="left", padx=8)

    tk.Button(
        botoes_cotacao,
        text="Voltar ao Menu",
        font=("Segoe UI", 10, "bold"),
        bg="#64748b",
        fg="white",
        relief="flat",
        padx=15,
        pady=8,
        cursor="hand2",
        command=abrir_menu_principal
    ).pack(side="left", padx=8)

# ==========================================================
# 5. MENU CALCULADORA
# ==========================================================
def abrir_calculadora():
    conteudo = criar_barra_menu()

    tk.Label(
        conteudo,
        text="Calculadora Operacional",
        font=("Segoe UI", 16, "bold"),
        bg="#f4f6f9",
        fg="#1e293b"
    ).pack(pady=(5, 5))

    tk.Label(
        conteudo,
        text="Operacoes: Adicao (+), Subtracao (-), Multiplicacao (*), Divisao (/), Porcentagem (%) e Somatoria (S+)",
        font=("Segoe UI", 9),
        bg="#f4f6f9",
        fg="#475569"
    ).pack(pady=(0, 12))

    calc_frame = tk.Frame(conteudo, bg="#1e293b", padx=14, pady=14)
    calc_frame.pack()

    lista_somatoria = []

    lbl_somatoria = tk.Label(
        calc_frame,
        text="Somatoria: 0.00",
        font=("Segoe UI", 9, "bold"),
        bg="#1e293b",
        fg="#38bdf8",
        anchor="e"
    )
    lbl_somatoria.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 4))

    visor = tk.Entry(
        calc_frame,
        font=("Segoe UI", 18, "bold"),
        justify="right",
        bd=0,
        bg="#334155",
        fg="white",
        width=18
    )
    visor.grid(row=1, column=0, columnspan=4, pady=(0, 10), ipady=8)

    def atualizar_label_somatoria():
        lbl_somatoria.config(text=f"Somatoria [{len(lista_somatoria)} itens]: {sum(lista_somatoria):.2f}")

    def clicar(valor):
        if valor == "C":
            visor.delete(0, tk.END)
        elif valor == "S+":
            try:
                num = float(visor.get().replace(",", "."))
                lista_somatoria.append(num)
                atualizar_label_somatoria()
                visor.delete(0, tk.END)
            except ValueError:
                messagebox.showwarning("Somatoria", "Digite um numero valido no visor para adicionar.")
        elif valor == "S=":
            total_soma = sum(lista_somatoria)
            visor.delete(0, tk.END)
            visor.insert(0, str(round(total_soma, 4)))
            lista_somatoria.clear()
            atualizar_label_somatoria()
        elif valor == "%":
            try:
                expressao = visor.get().replace(",", ".")
                if "+" in expressao:
                    base, perc = expressao.split("+")
                    res = float(base) + (float(base) * (float(perc) / 100))
                elif "-" in expressao:
                    base, perc = expressao.split("-")
                    res = float(base) - (float(base) * (float(perc) / 100))
                elif "*" in expressao:
                    base, perc = expressao.split("*")
                    res = float(base) * (float(perc) / 100)
                else:
                    res = float(expressao) / 100
                visor.delete(0, tk.END)
                visor.insert(0, str(round(res, 4)))
            except Exception:
                visor.delete(0, tk.END)
                visor.insert(0, "Erro")
        elif valor == "=":
            try:
                expressao = visor.get().replace(",", ".")
                resultado = eval(expressao)
                visor.delete(0, tk.END)
                visor.insert(0, str(round(resultado, 4)))
            except ZeroDivisionError:
                messagebox.showerror("Erro", "Divisao por zero nao e permitida.")
                visor.delete(0, tk.END)
            except Exception:
                visor.delete(0, tk.END)
                visor.insert(0, "Erro")
        else:
            visor.insert(tk.END, valor)

    botoes = [
        ("S+", 2, 0), ("S=", 2, 1), ("%", 2, 2), ("/", 2, 3),
        ("7", 3, 0),  ("8", 3, 1),  ("9", 3, 2), ("*", 3, 3),
        ("4", 4, 0),  ("5", 4, 1),  ("6", 4, 2), ("-", 4, 3),
        ("1", 5, 0),  ("2", 5, 1),  ("3", 5, 2), ("+", 5, 3),
        ("C", 6, 0),  ("0", 6, 1),  (".", 6, 2), ("=", 6, 3),
    ]

    for texto, linha, coluna in botoes:
        if texto == "=":
            cor = "#0284c7"
        elif texto == "C":
            cor = "#dc2626"
        elif texto in ("S+", "S=", "%"):
            cor = "#0f766e"
        else:
            cor = "#475569"

        tk.Button(
            calc_frame,
            text=texto,
            font=("Segoe UI", 11, "bold"),
            bg=cor,
            fg="white",
            relief="flat",
            width=5,
            height=1,
            cursor="hand2",
            command=lambda t=texto: clicar(t)
        ).grid(row=linha, column=coluna, padx=3, pady=3)

    tk.Button(
        conteudo,
        text="Sair do Programa Agora",
        font=("Segoe UI", 10, "bold"),
        bg="#dc2626",
        fg="white",
        relief="flat",
        padx=18,
        pady=6,
        cursor="hand2",
        command=sair_do_sistema
    ).pack(pady=15)

# ==========================================================
# INICIALIZACAO DA JANELA PRINCIPAL
# ==========================================================
janela = tk.Tk()
janela.title("FRETE - Sistema de Gestao Aerea")
janela.geometry("760x580")
janela.resizable(False, False)
janela.eval('tk::PlaceWindow . center')
mostrar_tela_boas_vindas()
janela.mainloop()