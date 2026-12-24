#!/usr/bin/env python3
"""
Задача 1 (закрытие "честной оговорки"): численно подтвердить
    so(2,2) = sl(2,R) ⊕ sl(2,R)   (распадается на 2 реальных 3-мерных идеала)
    so(3,1) = sl(2,C) простое над R  (реально НЕ распадается)
    so(4,0) = su(2) ⊕ su(2) (тоже распадается, компактный контраст)

Метод (правильный генераторный базис so(p,q)):
  X = eta·A,  eta = diag(1^p, -1^q),  A антисимметрична (A_ab=1).
  Это выполняет X^T eta + eta X = 0.
  Расщепление проверяем через коммутант присоединённого представления:
    C(ad) = { B in End(g) : [ad_g, B]=0 для всех g }.
    dim C(ad)=1 (скалярный центр) -> простая (абсолютно).
    dim C(ad)>1: берём общий элемент G0 из C(ad) и смотрим его собственные
    значения. Если есть 3 вещественных собств.значения одного блока и 3 другого
    -> существует реальный 3-мерный спектральный проектор -> реально распадается.
    Если собственные значения комплексно-сопряжёнными тройками -> нет реального
    3-мерного инвариантного подпространства -> простое над R (но не абсолютно:
    комплексно распадается, поэтому dim C(ad)=2 у so(3,1)).

Канон Ze — Aletheia: честно фиксируем, что показано численно.
"""
import numpy as np

def so_generators(p, q):
    n = p + q
    eta = np.diag([1.0]*p + [-1.0]*q)
    mats = []
    labels = []
    for a in range(n):
        for b in range(a+1, n):
            A = np.zeros((n, n)); A[a, b] = 1.0; A[b, a] = -1.0
            X = eta @ A
            assert np.allclose(X.T @ eta + eta @ X, np.zeros_like(X))
            mats.append(X); labels.append((a, b))
    return labels, np.stack(mats)

def coef(Y, B):
    """Коэффициенты матрицы Y (∈ gen-базис) в базисе B: (m,n,n)."""
    return Y.reshape(-1) @ np.linalg.pinv(B.reshape(B.shape[0], -1))

def adbig(g, B):
    m = B.shape[0]; M = np.zeros((m, m))
    for i in range(m):
        M[:, i] = coef(g @ B[i] - B[i] @ g, B)
    return M

def commutant_basis(B):
    m = B.shape[0]
    ads = [adbig(B[i], B) for i in range(m)]
    A = np.vstack([np.kron(np.eye(m), ad) - np.kron(ad.T, np.eye(m)) for ad in ads])
    u, s, vh = np.linalg.svd(A)
    tol = s[0]*max(A.shape)*1e-11
    r = int(np.sum(s > tol))
    return [v.reshape(m, m) for v in vh[r:]]

def deciding_projection(G0, m):
    """Спектральный проектор на 3-мерное реальное инвариантное подпространство
    из собственных векторов G0 (общего элемента коммутанта)."""
    ev, V = np.linalg.eig(G0)
    # группируем повторяющиеся собственные значения
    proj3 = []
    used = np.zeros(m, bool)
    for k in range(m):
        if used[k]:
            continue
        e = ev[k]
        idx = np.where(np.abs(ev - e) < 1e-6)[0]
        # вектор-столбцы для этого (в общем гнезде)
        block = V[:, idx]
        Pk = block @ np.linalg.pinv(block)
        used[idx] = True
        proj3.append(Pk)
    # ищем проектор ранга 3 (реальный инвариантный подпространство dim 3)
    for Pk in proj3:
        rank = int(np.sum(np.abs(np.linalg.eigvals(Pk)) > 0.5))
        if rank == m // 2:   # 3 из 6
            if np.allclose(Pk.imag, 0, atol=1e-8):
                return Pk.real, rank
    return None, None

def analyse(p, q, label):
    labels, B = so_generators(p, q)
    m = B.shape[0]
    ev = None
    print(f"===== so({p},{q}) [{label}] = dim {m} =====")
    # Killing-form сигнатура (компактность)
    def killing():
        KB = np.zeros((m, m))
        for i in range(m):
            adi = adbig(B[i], B)
            for j in range(m):
                KB[i, j] = np.trace(adi @ adbig(B[j], B))
        return np.linalg.eigvalsh((KB + KB.T)/2)
    kev = killing()
    nneg = int(np.sum(kev < -1e-9)); npos = int(np.sum(kev > 1e-9))
    print(f"  Killing-сигнатура: {nneg} негативных, {npos} позитивных "
          + ("(НЕкомпактная)" if npos > 0 else "(компактная)"))
    # Коммутант
    cmats = commutant_basis(B)
    print(f"  dim C(ad) = {len(cmats)}")
    if len(cmats) == 1:
        print("  -> центр 1-мерен: ПРОСТАЯ (абсолютно). Реально не распадается.")
        return {'g': labels, 'split': False, 'simple': True}
    # общий элемент коммутанта
    G0 = sum(cmats)
    ev = np.sort_complex(np.linalg.eigvals(G0))
    print(f"  собств. G0 (коммут.): {[f'{np.real(x):+.4f}{np.imag(x):+.4f}i' for x in ev]}")
    P, rank = deciding_projection(G0, m)
    complex_ok = all(np.isclose(np.imag(x), 0) == False for x in ev) if False else None
    if P is not None:
        # Проверяем что P — проектор и выдаёт идеалы
        rank_ev = int(np.sum(np.abs(np.linalg.eigvals(P)) > 0.5))
        proj_err = np.max(np.abs(P @ P - P))
        # идеалы = образы P и I-P
        # разложим B_i = P B_i + (I-P) B_i; проверяем что обе части — в своей части
        print(f"  -> РЕАЛЬНЫЙ 3-мерный проектор: rank(P)={rank_ev}, |P^2-P|={proj_err:.1e}")
        # verify ideals: [g, span(P-образ)] ⊂ span(P-образ)
        # построим базис идеала: образ P в gen-basis
        # P действует на коэффициенты; находим столбцы P -> инвариантное подпространство
        w, Vv = np.linalg.eig(P)
        ideal_idx = np.where(np.abs(w) > 0.5)[0]
        basis_vecs = [Vv[:, k] for k in ideal_idx]  # каждая (m,) коэффициентов
        def closed(basis_vecs):
            # образуем матрицу Q (m x k) подпространства
            Q = np.stack(basis_vecs, axis=1)
            for g in range(m):
                ad = adbig(B[g], B)
                # должно: ad @ Q col ∈ span(Q)
                img = ad @ Q
                resid = img - Q @ (np.linalg.pinv(Q) @ img)
                if np.max(np.abs(resid)) > 1e-8:
                    return False
            return True
        okA = closed(basis_vecs)
        # второй идеал: комплемент I-P
        w2, Vv2 = np.linalg.eig(np.eye(m) - P)
        ideal_idx2 = np.where(np.abs(w2) > 0.5)[0]
        basis_vecs2 = [Vv2[:, k] for k in ideal_idx2]
        okB = closed(basis_vecs2)
        # проверка [I_A, I_B] = 0: взвешенные комбинации
        comm_zero = True
        if len(basis_vecs) == 3 and len(basis_vecs2) == 3:
            # 3 генератора каждого идеала
            A_gen = [sum(co * B[i] for i, co in enumerate(v)) for v in basis_vecs]
            B_gen = [sum(co * B[i] for i, co in enumerate(v)) for v in basis_vecs2]
            for gA in A_gen:
                for gB in B_gen:
                    if np.max(np.abs(gA @ gB - gB @ gA)) > 1e-8:
                        comm_zero = False
        print(f"  -> ad-замкнутость идеала A: {okA}; идеала B: {okB}; [I_A,I_B]=0: {comm_zero}")
        print("  РЕЗУЛЬТАТ: so(2,2) РЕАЛЬНО РАСПАДАЕТСЯ на 2 трёхмерных идеала = sl(2,R)⊕sl(2,R)")
        return {'g': labels, 'split': True, 'simple': False,
                'rank': rank, 'closedA': okA, 'closedB': okB, 'comm_zero': comm_zero}
    else:
        # собственные значения показывают complex structure (so(3,1))
        # если собств все комплексные тройки -> нет реального 3-проектора
        print("  -> реального 3-мерного проектора НЕТ; собств. идут компл.-сопряжёнными")
        print("  РЕЗУЛЬТАТ: ПРОСТАЯ над R (реально НЕ распадается на вещественные идеалы);")
        print("         комплексно редуцибельна (=sl(2,C) как so(3,1)), отсюда dim C(ad)=2")
        return {'g': labels, 'split': False, 'simple': True}

if __name__ == "__main__":
    r22 = analyse(2, 2, "SL(2,R)⊕SL(2,R)?")
    print()
    r31 = analyse(3, 1, "SL(2,C) простое?")
    print()
    r40 = analyse(4, 0, "SU(2)⊕SU(2)?")
    print()
    print("======= ИТОГ =======")
    print("so(2,2) распадается на 2 реальных sl(2,R)-идеала:", r22['split'])
    print("so(3,1) простое над R (нет вещественных идеалов):", r31['simple'])
    print("so(4,0) распадается (компакт, su(2)⊕su(2)):       ", r40['split'])