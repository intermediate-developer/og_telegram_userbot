import sympy
from sympy import *
from telethon import events
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO
from fpdf import FPDF
import os
from bot import client
import uuid

PREFIX = r"\$"

# Use degrees by default for trig
x, y, z = symbols('x y z')
sympy.init_printing(use_unicode=True)

GRAPH_DIR = "graphs"
os.makedirs(GRAPH_DIR, exist_ok=True)

@client.on(events.NewMessage(pattern=rf"^{PREFIX}calculate (.+)"))
async def advanced_calculator(event):
    expr = event.pattern_match.group(1)
    try:
        result = handle_expression(expr.strip())
        if isinstance(result, tuple) and result[0] == "file":
            await event.reply("📊 Chart generated:", file=result[1])
        else:
            await event.reply(f"📐 **Result:**\n`{result}`")
    except ZeroDivisionError:
        await event.reply("❌ Error: Division by zero is undefined.")
    except Exception as e:
        await event.reply(f"❌ Error: {e}")

def handle_expression(expr):
    expr = expr.replace("^", "**")
    
    if expr.startswith("solve"):
        eq = expr.split("solve", 1)[1].strip()
        return solve(eq, x)

    elif expr.startswith("derivative"):
        f = expr.split("derivative", 1)[1].strip()
        return diff(f, x)

    elif expr.startswith("integrate"):
        f = expr.split("integrate", 1)[1].strip()
        return integrate(f, x)

    elif expr.startswith("limit"):
        f = expr.split("limit", 1)[1].strip()
        return limit(f, x, oo)

    elif expr.startswith("matrix"):
        lines = expr.splitlines()[1:]
        matrix_list = [list(map(sympify, row.split())) for row in lines]
        mat = Matrix(matrix_list)
        det = mat.det()
        inv = mat.inv() if det != 0 else "Not Invertible"
        return f"📏 Matrix:\n{mat}\n\n📌 Determinant: {det}\n🧮 Inverse:\n{inv}"

    elif expr.startswith("vector"):
        parts = expr.split()
        vec1 = Matrix([float(x) for x in parts[1].split(",")])
        vec2 = Matrix([float(x) for x in parts[2].split(",")])
        dot = vec1.dot(vec2)
        cross = vec1.cross(vec2)
        return f"🧲 Dot: {dot}\n🔀 Cross: {cross}"

    elif expr.startswith("plot"):
        formula = expr.split("plot", 1)[1].strip()
        x_vals = np.linspace(-10, 10, 100)
        y_vals = [float(sympy.lambdify(x, formula, modules=['numpy'])(val)) for val in x_vals]
        fig, ax = plt.subplots()
        ax.plot(x_vals, y_vals, label=formula)
        ax.legend()
        ax.grid(True)
        file_path = save_plot(fig, "line")
        return "file", file_path

    elif expr.startswith("bar"):
        items = expr.split("bar", 1)[1].strip().split(",")
        labels = [i.split(":")[0].strip() for i in items]
        values = [float(i.split(":")[1]) for i in items]
        fig, ax = plt.subplots()
        ax.bar(labels, values)
        file_path = save_plot(fig, "bar")
        return "file", file_path

    elif expr.startswith("pie"):
        items = expr.split("pie", 1)[1].strip().split(",")
        labels = [i.split(":")[0].strip() for i in items]
        values = [float(i.split(":")[1]) for i in items]
        fig, ax = plt.subplots()
        ax.pie(values, labels=labels, autopct="%1.1f%%")
        file_path = save_plot(fig, "pie")
        return "file", file_path

    elif expr.startswith("hist"):
        data = list(map(float, expr.split("hist", 1)[1].strip().split()))
        fig, ax = plt.subplots()
        ax.hist(data, bins='auto')
        file_path = save_plot(fig, "hist")
        return "file", file_path

    elif expr.startswith("scatter"):
        parts = expr.split("scatter", 1)[1].strip().split(";")
        x_vals = list(map(float, parts[0].split()))
        y_vals = list(map(float, parts[1].split()))
        fig, ax = plt.subplots()
        ax.scatter(x_vals, y_vals)
        file_path = save_plot(fig, "scatter")
        return "file", file_path

    else:
        val = sympify(expr)
        evald = val.evalf()
        if evald == zoo or evald == oo or evald == -oo:
            return "⚠️ Result: Infinity or Undefined"
        return evald

def save_plot(fig, name):
    file_path = os.path.join(GRAPH_DIR, f"{uuid.uuid4().hex}_{name}.png")
    fig.savefig(file_path)
    plt.close(fig)
    return file_path
