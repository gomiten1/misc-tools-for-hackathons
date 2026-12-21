-- Pégalo en Supabase → SQL Editor. Tabla por usuario con RLS (cada quien ve lo suyo).
create table items (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  text text not null,
  created_at timestamptz not null default now()
);

alter table items enable row level security;

create policy "dueño ve y edita lo suyo" on items
  for all
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);
