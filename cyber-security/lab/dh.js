function modPow(base, exp, mod) {          // square-and-multiply with BigInt
  let result = 1n; base = BigInt(base) % BigInt(mod); exp = BigInt(exp); mod = BigInt(mod);
  while (exp > 0n) {
    if (exp & 1n) result = (result * base) % mod;
    base = (base * base) % mod;
    exp >>= 1n;
  }
  return result;
}
function dh(G, P, a, b) {
  const A = modPow(G, a, P);              // Alice's public key  = G^a mod P
  const B = modPow(G, b, P);              // Bob's public key    = G^b mod P
  const kA = modPow(B, a, P);             // Alice computes      = B^a mod P
  const kB = modPow(A, b, P);             // Bob computes        = A^b mod P
  console.log(`G=${G} P=${P} a=${a} b=${b} -> A=${A} B=${B} keyAlice=${kA} keyBob=${kB} match=${kA===kB}`);
}
dh(9, 23, 14, 15);
dh(2, 19, 14, 15);
dh(19, 67, 14, 15);
console.log("naive 19**15 % 67 =", (19**15) % 67, " correct =", modPow(19,15,67));
