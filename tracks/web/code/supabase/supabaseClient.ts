// npm i @supabase/supabase-js     (antes: corre schema.sql en Supabase → SQL Editor)
// Funciona en Next.js y en Vite sin editar el archivo; solo cambia el nombre de las variables:
//   Next.js (.env.local): NEXT_PUBLIC_SUPABASE_URL=...  NEXT_PUBLIC_SUPABASE_ANON_KEY=...
//   Vite    (.env):       VITE_SUPABASE_URL=...         VITE_SUPABASE_ANON_KEY=...
// La anon key es pública por diseño; la seguridad la da RLS (ver schema.sql). Nunca uses la service_role en el front.
// Sin probar (2026-12-20): necesita un proyecto Supabase. Si mezclas ambos tipos de variables, gana VITE_.
import { createClient } from "@supabase/supabase-js";

// Vite expone import.meta.env; en Next es undefined y se usa process.env (que Next reemplaza al compilar).
const viteEnv = (import.meta as any).env ?? {};
const url: string | undefined = viteEnv.VITE_SUPABASE_URL ?? process.env.NEXT_PUBLIC_SUPABASE_URL;
const anonKey: string | undefined = viteEnv.VITE_SUPABASE_ANON_KEY ?? process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY;

if (!url || !anonKey) {
  throw new Error("Faltan las variables de Supabase (URL y ANON_KEY): revisa el nombre según uses Next o Vite");
}

export const supabase = createClient(url, anonKey);

// Login sin contraseña (te llega un link por correo)
export const signInWithEmail = (email: string) =>
  supabase.auth.signInWithOtp({ email });

// Login con Google (configura el proveedor en el panel de Supabase)
export const signInWithGoogle = () =>
  supabase.auth.signInWithOAuth({ provider: "google" });

export const signOut = () => supabase.auth.signOut();

export const addItem = (text: string) => supabase.from("items").insert({ text });

export const listItems = () =>
  supabase.from("items").select("*").order("created_at", { ascending: false });
