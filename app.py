import streamlit as st
import sympy as sp

st.set_page_config(page_title="Giải Hệ Phương Trình 2 Ẩn", page_icon="📘")

st.title("📘 Giải Hệ Phương Trình 2 Ẩn - Trình Bày Chi Tiết")
st.write("Nhập các hệ số để giải và xem **lời giải chi tiết**:")

# Nhập hệ số
col1, col2 = st.columns(2)
with col1:
    a1 = st.number_input("a₁ (phương trình 1)", value=-2.0)
    b1 = st.number_input("b₁ (phương trình 1)", value=1.0)
    c1 = st.number_input("c₁ (phương trình 1)", value=5.0)
with col2:
    a2 = st.number_input("a₂ (phương trình 2)", value=1.0)
    b2 = st.number_input("b₂ (phương trình 2)", value=3.0)
    c2 = st.number_input("c₂ (phương trình 2)", value=1.0)

if st.button("Giải hệ phương trình"):
    # Biến
    x, y = sp.symbols('x y')

    # Hệ phương trình
    eq1 = sp.Eq(a1*x + b1*y, c1)
    eq2 = sp.Eq(a2*x + b2*y, c2)

    st.subheader("🧮 Hệ phương trình đã cho:")
    st.latex(fr"\begin{{cases}} {a1}x + {b1}y = {c1} \\ {a2}x + {b2}y = {c2} \end{{cases}}")

    # Giải bằng sympy
    solution = sp.solve((eq1, eq2), (x, y), dict=True)

    if not solution:
        st.error("❌ Hệ phương trình vô nghiệm.")
    else:
        sol = solution[0]
        x_val = float(sol[x])
        y_val = float(sol[y])

        st.success(f"✅ Hệ có nghiệm duy nhất: x = {x_val:.2f}, y = {y_val:.2f}")

        st.subheader("🧾 Lời giải chi tiết:")

        # Bước 1: Rút y từ PT1 (nếu có thể)
        if b1 != 0:
            st.write("**Bước 1:** Từ phương trình (1), ta rút `y` theo `x`:")
            y_expr = (c1 - a1*x) / b1
            st.latex(fr"y = \frac{{{c1} - ({a1})x}}{{{b1}}} = {sp.simplify(y_expr)}")
            
            st.write("**Bước 2:** Thay vào phương trình (2):")
            eq_sub = sp.simplify(a2*x + b2*y_expr - c2)
            st.latex(fr"{a2}x + {b2}\left({sp.latex(y_expr)}\right) = {c2}")
            st.latex(fr"{sp.simplify(eq_sub)} = 0")

            st.write("**Bước 3:** Giải ra `x`:")
            x_sol = sp.solve(eq_sub, x)
            st.latex(fr"x = {sp.simplify(x_sol[0])} = {x_val:.2f}")

            st.write("**Bước 4:** Thay `x` vào (1) để tìm `y`:")
            y_sol = y_expr.subs(x, x_val)
            st.latex(fr"y = {sp.simplify(y_expr)} = {y_val:.2f}")

            st.success(fr"⟹ Hệ có nghiệm duy nhất: (x, y) = ({x_val:.2f}, {y_val:.2f})")
        else:
            st.info("AI đang xử lý trường hợp đặc biệt (b₁ = 0). Hệ vẫn có thể giải được.")
            sol = sp.solve((eq1, eq2), (x, y))
            st.write(sol)
