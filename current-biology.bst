%% Local numeric bibliography for this manuscript.
%% No sorting pass. BibTeX visits entries in citation order.
%% Natbib uses the short author label for narrative citations.
ENTRY
  { address author doi edition journal note number pages publisher title
    url volume year }
  {} {}

INTEGERS { i total entries }

FUNCTION {family}
{ author i "{vv~}{ll}" format.name$ }

FUNCTION {start.entry}
{ newline$
  "\bibitem[{" write$
  author num.names$ 'total :=
  #1 'i :=
  family write$
  total #2 >
    { " et~al." write$ }
    { total #2 =
        { " and " write$ #2 'i := family write$ }
        'skip$
      if$
    }
  if$
  "(" write$ year write$ ")}]{" write$ cite$ write$ "}" write$ newline$
  #1 'i :=
  { total i < { #0 } { #1 } if$ }
  { i #1 > { ", " write$ } 'skip$ if$
    author i "{vv~}{ll}{, jj}{ f{}}" format.name$ write$
    i #1 + 'i :=
  }
  while$
  ". " write$ newline$
  "\newblock " write$ title add.period$ write$ newline$
  "\newblock " write$
}

FUNCTION {links}
{ url empty$
    'skip$
    { " \url{" write$ url write$ "}" write$
      doi empty$ { "." write$ } { "," write$ } if$
    }
  if$
  doi empty$
    'skip$
    { " \href{https://doi.org/" write$ doi write$
      "}{doi: \detokenize{" write$ doi write$ "}}." write$
    }
  if$
  note empty$ 'skip$ { " " write$ note add.period$ write$ } if$
  newline$
}

FUNCTION {article}
{ start.entry
  journal add.period$ write$ " " write$ year write$
  volume empty$ 'skip$ { "; " write$ volume write$ } if$
  number empty$ 'skip$ { "(" write$ number write$ ")" write$ } if$
  pages empty$ 'skip$ { ":" write$ pages write$ } if$
  "." write$ links
}

FUNCTION {book}
{ start.entry
  edition empty$ 'skip$ { edition write$ " ed. " write$ } if$
  address empty$ 'skip$ { address write$ ": " write$ } if$
  publisher write$ "; " write$ year write$ "." write$
  links
}

FUNCTION {default.type}
{ "Unsupported reference type for " cite$ * warning$ }

FUNCTION {count.entry}
{ entries #1 + 'entries := }

FUNCTION {open.list}
{ "\begin{thebibliography}{" write$ entries int.to.str$ write$ "}" write$ newline$ }

FUNCTION {close.list}
{ "\end{thebibliography}" write$ newline$ }

READ
ITERATE {count.entry}
EXECUTE {open.list}
ITERATE {call.type$}
EXECUTE {close.list}
