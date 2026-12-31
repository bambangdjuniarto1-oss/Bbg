"""Retarget mocap CMU (BVH cgspeed) -> pustaka Action Blender untuk rig cmu_mb.
   python3 render/frk_motion.py CHAR.blend BVHDIR OUT.blend"""
import bpy, sys, re, math
import numpy as np
from mathutils import Matrix, Vector, Quaternion
CH, BD, OUT = sys.argv[1:4]; FPS = 30
# nama: (berkas, dari, sampai (frame sumber 120 fps), siklus jalan?)
CL = {"walk1": ("07_01", 0, 0, 1), "walk2": ("35_01", 0, 0, 1), "walk3": ("08_01", 0, 0, 1), "walk4": ("39_02", 0, 0, 1), "stroll": ("07_12", 0, 0, 1),
      "talk1": ("18_08", 200, 1700, 0), "talk2": ("19_08", 200, 1700, 0), "laugh1": ("13_14", 300, 1700, 0), "laugh2": ("14_17", 300, 1700, 0),
      "wave1": ("141_16", 0, 0, 0), "call1": ("13_28", 300, 1900, 0), "call2": ("14_24", 300, 1900, 0), "dance1": ("60_01", 200, 1500, 0), "dance2": ("18_15", 100, 1000, 0),
      "mix1": ("143_25", 0, 0, 0), "mix2": ("111_36", 0, 1200, 0), "mix3": ("114_13", 200, 1700, 0)}

def parse(f):
    T = open(f).read().split("MOTION"); J = []; st = []; off = None
    for ln in T[0].splitlines():
        w = ln.split()
        if not w: continue
        if w[0] in ("ROOT", "JOINT"): J.append(dict(n=w[1], p=st[-1] if st else -1, o=None, c=None)); cur = len(J) - 1
        elif w[0] == "End": cur = -9
        elif w[0] == "{": st.append(cur)
        elif w[0] == "}": st.pop()
        elif w[0] == "OFFSET":
            v = np.array(list(map(float, w[1:4])))
            if st[-1] >= 0: J[st[-1]]["o"] = v
            else: J[st[-2]]["e"] = v
        elif w[0] == "CHANNELS": J[st[-1]]["c"] = w[2:]
    L = T[1].strip().splitlines(); D = np.array([list(map(float, l.split())) for l in L[2:] if l.strip()])
    return J, D
B = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)      # y-atas -> z-atas
def R(ax, d):
    a = np.radians(d); c, s = np.cos(a), np.sin(a); z = np.zeros_like(a); o = z + 1
    M = {"X": [[o, z, z], [z, c, -s], [z, s, c]], "Y": [[c, z, s], [z, o, z], [-s, z, c]], "Z": [[c, -s, z], [s, c, z], [z, z, o]]}[ax]
    return np.moveaxis(np.array(M), -1, 0)
def fk(J, D):
    n = len(D); G = []; P = []; i = 0
    for j in J:
        r = np.broadcast_to(np.eye(3), (n, 3, 3)); t = np.broadcast_to(j["o"], (n, 3)).copy()
        for c in j["c"]:
            if "position" in c: t["XYZ".index(c[0]) if False else slice(None)][:, "XYZ".index(c[0])] = D[:, i] 
            else: r = r @ R(c[0], D[:, i])
            i += 1
        if j["p"] < 0: G.append(r); P.append(t)
        else: g = G[j["p"]]; P.append(P[j["p"]] + np.einsum("nij,nj->ni", g, t)); G.append(g @ r)
    G = [B @ g @ B.T for g in G]; P = [p @ B.T for p in P]
    return G, P

bpy.ops.wm.open_mainfile(filepath=CH)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE"); arm = rig.data; bones = arm.bones
rest = {b.name: np.array(b.matrix_local.to_3x3()) for b in bones}
SW = ("Arm", "ForeArm", "UpLeg", "Leg")
hipz = bones["Hips"].head_local.z
def align(a, b):
    return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
order = [b.name for b in bones if True]; order.sort(key=lambda n: len(bones[n].parent_recursive))
acts = []
for nm, (f, a, z, cyc) in CL.items():
    J, D = parse(f"{BD}/{f}.bvh"); D = D[1:]                 # frame 0 = pose T
    if z: D = D[a:z]
    D = D[::4]; G, P = fk(J, D); idx = {j["n"]: i for i, j in enumerate(J)}; n = len(D)
    hip = P[idx["Hips"]]; sc = hipz / np.median(hip[:, 2]) if nm[:4] in ("walk", "stro", "talk", "laug") else hipz / np.percentile(hip[:, 2], 70)
    # hadap -Y: arah hadap = rata-rata sumbu depan pinggul
    fw = np.stack([g[:, 1] * -1 for g in G[idx["Hips"]]]); fx, fy = fw[:, 0].mean(), fw[:, 1].mean(); yaw = math.atan2(fx, -fy)
    if cyc:
        d = hip[-1] - hip[0]; yaw = math.atan2(d[0], -d[1])
    Z = np.array(Matrix.Rotation(-yaw, 3, "Z"))
    A = {}
    for b in bones:
        if b.name in idx and any(b.name.endswith(s) for s in SW):
            ch = [j for j in J if j["p"] == idx[b.name]]
            ds = B @ (ch[0]["o"] if ch else J[idx[b.name]]["e"]); dt = (b.children[0].head_local - b.head_local) if b.children else b.tail_local - b.head_local
            A[b.name] = align(dt, ds)
    Q = {}; W = {}
    for b in order:
        g = Z @ G[idx[b]] if b in idx else None
        W[b] = g @ (A.get(b, np.eye(3))) @ rest[b] if g is not None else W[bones[b].parent.name] @ (rest[bones[b].parent.name].T @ rest[b])
        pr = bones[b].parent
        if pr: loc = np.transpose(W[pr.name], (0, 2, 1)) @ W[b]; bas = (rest[pr.name].T @ rest[b]).T @ loc
        else: bas = rest[b].T @ W[b]
        Q[b] = np.array([Matrix(m).to_quaternion()[:] for m in bas])
    for q in Q.values():
        for i in range(1, n):
            if q[i] @ q[i - 1] < 0: q[i] *= -1
    pos = (hip - hip[0]) @ Z.T * sc; pos[:, 2] = hip[:, 2] * sc - hipz; stride = 0
    s, e = 0, n - 1
    if cyc:                                                  # cari satu siklus langkah penuh terbaik
        X = np.concatenate([Q[b] for b in ("LeftUpLeg", "RightUpLeg", "LeftLeg", "RightLeg", "LeftArm", "RightArm")], 1); best = 9e9
        for i in range(2, max(3, n - 26)):
            for k in range(24, 44):
                if i + k >= n - 1: break
                dd = ((X[i] - X[i + k]) ** 2).sum() + ((X[i + 1] - X[i + k + 1]) ** 2).sum()
                if dd < best: best, s, e = dd, i, i + k
        stride = float(np.hypot(*(pos[e] - pos[s])[:2])) / (e - s) * FPS
    N = e - s + 1; lin = np.linspace(0, 1, N)[:, None]; p = pos[s:e + 1].copy()
    if cyc: p[:, :2] -= p[0, :2] + (p[-1, :2] - p[0, :2]) * lin
    else: p[:, :2] -= p[:, :2].mean(0)
    p[:, 2] -= max(0, np.percentile(p[:, 2], 50)) if False else 0
    if cyc: p -= (p[-1] - p[0]) * lin * np.array([0, 0, 1])
    act = bpy.data.actions.new(nm); act.use_fake_user = True
    rig.animation_data_create(); rig.animation_data.action = act
    for b in order:
        q = Q[b][s:e + 1].copy()
        if cyc: q -= (q[-1] - q[0]) * lin; q /= np.linalg.norm(q, axis=1)[:, None]
        rig.pose.bones[b].rotation_mode = "QUATERNION"
        if np.abs(q - q[0]).max() < 1e-5 and abs(q[0][0]) > .99999: continue
        for c in range(4):
            fc = act.fcurve_ensure_for_datablock(rig, f'pose.bones["{b}"].rotation_quaternion', index=c)
            fc.keyframe_points.add(N); co = np.empty(N * 2); co[0::2] = np.arange(N) + 1; co[1::2] = q[:, c]; fc.keyframe_points.foreach_set("co", co); fc.update()
    lp = p @ rest["Hips"]                                    # dunia -> lokal tulang
    for c in range(3):
        fc = act.fcurve_ensure_for_datablock(rig, 'pose.bones["Hips"].location', index=c)
        fc.keyframe_points.add(N); co = np.empty(N * 2); co[0::2] = np.arange(N) + 1; co[1::2] = lp[:, c]; fc.keyframe_points.foreach_set("co", co); fc.update()
    act["n"] = N; act["speed"] = stride; act["cyc"] = cyc; acts.append(act); print("CLIP", nm, N, round(stride, 2), "err", round(best, 3) if cyc else "")
bpy.data.libraries.write(OUT, set(acts), fake_user=True)
