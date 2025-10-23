import random
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
from datetime import datetime

# ============================================================================
# LÓGICA DE GERAÇÃO DE PROMPT
# ============================================================================

class PromptGenerator:
    """Classe responsável pela geração inteligente de prompts para Suno AI."""
    
    # Mapeamento de gêneros para vibes/moods
    GENRE_VIBES = {
        "Pop": ["catchy", "upbeat", "radio-friendly", "energetic"],
        "Rock": ["driving", "energetic", "heavy", "powerful"],
        "Samba": ["joyful", "rhythmic", "brazilian party", "festive"],
        "MPB": ["introspective", "smooth", "acoustic", "poetic"],
        "Romântico": ["sentimental", "intimate", "heartfelt", "emotional"],
        "Hip-Hop": ["gritty", "boom-bap", "urban", "rhythmic"],
        "Eletrônica": ["pulsating", "ambient", "dance", "futuristic"],
        "Bossa Nova": ["smooth", "sophisticated", "jazzy", "relaxing"],
        "Funk": ["groovy", "funky", "dance", "energetic"],
        "Reggae": ["chill", "relaxing", "tropical", "laid-back"],
    }
    
    # Qualidades de produção
    PRODUCTION_QUALITIES = [
        "high quality production",
        "professional sound",
        "studio quality",
        "crystal clear audio",
        "polished mix",
    ]
    
    @staticmethod
    def gerar_prompt(genero, estilo_artista, instrumentos_selecionados, 
                     tempo=None, tom=None, qualidade_producao=True):
        """
        Gera um prompt estruturado para o Suno AI.
        
        Args:
            genero (str): Gênero musical selecionado
            estilo_artista (str): Artista ou estilo de referência
            instrumentos_selecionados (list): Lista de instrumentos
            tempo (str, optional): Tempo da música (slow, medium, fast)
            tom (str, optional): Tom/mood adicional
            qualidade_producao (bool): Incluir qualidade de produção
            
        Returns:
            str: Prompt formatado para Suno AI
        """
        
        # Seleciona uma vibe apropriada para o gênero
        vibes = PromptGenerator.GENRE_VIBES.get(genero, ["melancholic", "dreamy"])
        vibe = random.choice(vibes)
        
        # Formata instrumentos
        if instrumentos_selecionados:
            instrumentos_str = ", ".join(instrumentos_selecionados)
        else:
            instrumentos_str = "full band"
        
        # Constrói o prompt base
        prompt_parts = []
        
        # Parte 1: Gênero e Vibe
        prompt_parts.append(f"({genero} music), ({vibe} mood)")
        
        # Parte 2: Instrumentos
        prompt_parts.append(f"featuring {instrumentos_str}")
        
        # Parte 3: Estilo/Artista
        prompt_parts.append(f"in the style of {estilo_artista}")
        
        # Parte 4: Tempo (opcional)
        if tempo:
            prompt_parts.append(f"({tempo} tempo)")
        
        # Parte 5: Tom adicional (opcional)
        if tom:
            prompt_parts.append(f"({tom})")
        
        # Junta as partes
        prompt = ", ".join(prompt_parts) + "."
        
        # Adiciona qualidade de produção
        if qualidade_producao:
            qualidade = random.choice(PromptGenerator.PRODUCTION_QUALITIES)
            prompt += f" ({qualidade})"
        
        return prompt

# ============================================================================
# INTERFACE GRÁFICA (GUI)
# ============================================================================

class SunoPromptGeneratorApp:
    """Aplicação GUI para geração de prompts Suno AI."""
    
    def __init__(self, master):
        """Inicializa a aplicação."""
        self.master = master
        master.title("Gerador de Prompt Suno AI")
        master.geometry("750x750")
        master.resizable(True, True)
        
        # Configurar estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Dados de Exemplo
        self.generos = [
            "Pop", "Rock", "Samba", "MPB", "Romântico", 
            "Hip-Hop", "Eletrônica", "Bossa Nova", "Funk", "Reggae"
        ]
        self.estilos = [
            "Seu Jorge", "Anitta", "Legião Urbana", "Tom Jobim", 
            "Marisa Monte", "Drake", "Daft Punk", "Gilberto Gil",
            "Criolo", "Liniker"
        ]
        self.instrumentos_opcoes = [
            "Acoustic Guitar", "Electric Guitar", "Piano", "Drums", 
            "Bass", "Strings", "Saxophone", "Synth Pad", "Violin", "Flute"
        ]
        self.tempos = ["Slow", "Medium", "Fast", "Moderate"]
        self.tons_adicionais = ["Melancholic", "Uplifting", "Dark", "Bright", "Mysterious"]
        
        # Variáveis de Controle
        self.genero_var = tk.StringVar(master)
        self.estilo_var = tk.StringVar(master)
        self.tempo_var = tk.StringVar(master)
        self.tom_var = tk.StringVar(master)
        self.qualidade_var = tk.BooleanVar(master, value=True)
        self.instrumentos_vars = {
            inst: tk.BooleanVar(master) for inst in self.instrumentos_opcoes
        }
        
        # Histórico de prompts
        self.historico = []
        
        # Configurar o layout principal
        self.criar_interface()
        
    def criar_interface(self):
        """Cria todos os elementos da interface."""
        
        # Frame principal com scrollbar
        main_frame = ttk.Frame(self.master, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = ttk.Label(
            main_frame, 
            text="Gerador de Prompt Suno AI", 
            font=("Helvetica", 18, "bold")
        )
        titulo.pack(pady=10)
        
        # Subtítulo
        subtitulo = ttk.Label(
            main_frame,
            text="Configure os parâmetros e gere prompts para suas músicas",
            font=("Helvetica", 10, "italic")
        )
        subtitulo.pack(pady=(0, 15))
        
        # --- SEÇÃO DE CONFIGURAÇÃO ---
        config_frame = ttk.LabelFrame(main_frame, text="Configuração", padding="10")
        config_frame.pack(fill='x', pady=10)
        
        # Gênero
        self.criar_dropdown(
            config_frame, 
            "Gênero Musical:", 
            self.genero_var, 
            self.generos
        )
        
        # Estilo/Artista
        self.criar_dropdown(
            config_frame,
            "Estilo/Artista:",
            self.estilo_var,
            self.estilos
        )
        
        # Tempo
        self.criar_dropdown(
            config_frame,
            "Tempo:",
            self.tempo_var,
            self.tempos
        )
        
        # Tom Adicional
        self.criar_dropdown(
            config_frame,
            "Tom Adicional:",
            self.tom_var,
            self.tons_adicionais
        )
        
        # Qualidade de Produção
        qualidade_frame = ttk.Frame(config_frame)
        qualidade_frame.pack(fill='x', pady=5)
        ttk.Checkbutton(
            qualidade_frame,
            text="Incluir Qualidade de Produção",
            variable=self.qualidade_var
        ).pack(side=tk.LEFT)
        
        # --- SEÇÃO DE INSTRUMENTOS ---
        inst_frame = ttk.LabelFrame(main_frame, text="Instrumentos (Opcional)", padding="10")
        inst_frame.pack(fill='x', pady=10)
        
        # Frame para organizar em colunas
        cols_frame = ttk.Frame(inst_frame)
        cols_frame.pack(fill='x')
        
        col = 0
        row = 0
        max_cols = 3
        
        for inst, var in self.instrumentos_vars.items():
            cb = ttk.Checkbutton(cols_frame, text=inst, variable=var)
            cb.grid(row=row, column=col, sticky='w', padx=5, pady=2)
            
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
        
        # --- SEÇÃO DE BOTÕES ---
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill='x', pady=15)
        
        ttk.Button(
            btn_frame,
            text="Gerar Prompt",
            command=self.exibir_prompt
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            btn_frame,
            text="Copiar Prompt",
            command=self.copiar_prompt
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            btn_frame,
            text="Limpar",
            command=self.limpar_campos
        ).pack(side=tk.LEFT, padx=5)
        
        # --- SEÇÃO DE RESULTADO ---
        resultado_frame = ttk.LabelFrame(main_frame, text="Prompt Gerado", padding="10")
        resultado_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.prompt_text = scrolledtext.ScrolledText(
            resultado_frame,
            height=6,
            width=80,
            wrap=tk.WORD,
            font=("Courier", 10)
        )
        self.prompt_text.pack(fill=tk.BOTH, expand=True)
        
        # --- SEÇÃO DE HISTÓRICO ---
        historico_frame = ttk.LabelFrame(main_frame, text="Histórico", padding="10")
        historico_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.historico_text = scrolledtext.ScrolledText(
            historico_frame,
            height=4,
            width=80,
            wrap=tk.WORD,
            font=("Courier", 9),
            state=tk.DISABLED
        )
        self.historico_text.pack(fill=tk.BOTH, expand=True)
        
        # Botão para exportar histórico
        ttk.Button(
            historico_frame,
            text="Exportar Histórico",
            command=self.exportar_historico
        ).pack(pady=5)
        
    def criar_dropdown(self, parent, label_text, var, options):
        """Cria um label e um Combobox para seleção."""
        frame = ttk.Frame(parent)
        frame.pack(fill='x', pady=5)
        
        ttk.Label(frame, text=label_text, width=20).pack(side=tk.LEFT)
        
        if options:
            var.set(options[0])
        
        combobox = ttk.Combobox(
            frame,
            textvariable=var,
            values=options,
            state="readonly",
            width=40
        )
        combobox.pack(side=tk.LEFT, fill='x', expand=True)
    
    def exibir_prompt(self):
        """Coleta as seleções e exibe o prompt gerado."""
        genero = self.genero_var.get()
        estilo = self.estilo_var.get()
        tempo = self.tempo_var.get()
        tom = self.tom_var.get()
        qualidade = self.qualidade_var.get()
        instrumentos = [
            inst for inst, var in self.instrumentos_vars.items() if var.get()
        ]
        
        if not genero or not estilo:
            messagebox.showerror(
                "Erro",
                "Por favor, selecione um Gênero e um Estilo/Artista."
            )
            return
        
        # Gera o prompt
        prompt = PromptGenerator.gerar_prompt(
            genero,
            estilo,
            instrumentos,
            tempo=tempo if tempo else None,
            tom=tom if tom else None,
            qualidade_producao=qualidade
        )
        
        # Exibe o prompt
        self.prompt_text.delete(1.0, tk.END)
        self.prompt_text.insert(tk.END, prompt)
        
        # Adiciona ao histórico
        timestamp = datetime.now().strftime("%H:%M:%S")
        entrada_historico = f"[{timestamp}] {prompt}\n"
        self.historico.append(entrada_historico)
        
        # Atualiza a exibição do histórico
        self.atualizar_historico()
    
    def atualizar_historico(self):
        """Atualiza a exibição do histórico."""
        self.historico_text.config(state=tk.NORMAL)
        self.historico_text.delete(1.0, tk.END)
        
        # Exibe os últimos 10 prompts
        for entrada in self.historico[-10:]:
            self.historico_text.insert(tk.END, entrada)
        
        self.historico_text.config(state=tk.DISABLED)
    
    def copiar_prompt(self):
        """Copia o prompt gerado para a área de transferência."""
        prompt = self.prompt_text.get(1.0, tk.END).strip()
        if prompt:
            self.master.clipboard_clear()
            self.master.clipboard_append(prompt)
            messagebox.showinfo(
                "Copiado",
                "Prompt copiado para a área de transferência!"
            )
        else:
            messagebox.showwarning(
                "Atenção",
                "Nenhum prompt para copiar. Gere um prompt primeiro."
            )
    
    def limpar_campos(self):
        """Limpa todos os campos de entrada."""
        self.prompt_text.delete(1.0, tk.END)
        for var in self.instrumentos_vars.values():
            var.set(False)
        messagebox.showinfo("Limpeza", "Campos limpos com sucesso!")
    
    def exportar_historico(self):
        """Exporta o histórico para um arquivo JSON."""
        if not self.historico:
            messagebox.showwarning(
                "Histórico Vazio",
                "Não há prompts no histórico para exportar."
            )
            return
        
        filename = f"historico_prompts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.historico, f, ensure_ascii=False, indent=2)
            
            messagebox.showinfo(
                "Exportado",
                f"Histórico exportado para: {filename}"
            )
        except Exception as e:
            messagebox.showerror(
                "Erro",
                f"Erro ao exportar histórico: {str(e)}"
            )

# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = SunoPromptGeneratorApp(root)
    root.mainloop()

