go :- hypothesize(TrainingMedium),
      write('The recommended training medium is: '),
      write(TrainingMedium),
      nl,
      undo.

/* Hypotheses on training mediums */
hypothesize(workshop)       :- workshop, !.
hypothesize(lecture)        :- lecture, !.
hypothesize(videocassette)  :- videocassette, !.
hypothesize(role_play)      :- role_play, !.
hypothesize(unknown).   /* No suitable medium found */

/* Rules to determine the training medium */

/*Rule 9*/ 
workshop :-
    stimulus_situation(physical_object),
    stimulus_response(hands_on),
    verify(feedback_required).

/*Rule 11*/ 
videocassette :-
    stimulus_situation(visual),
    stimulus_response(documented),
    verify(feedback_not_required).

/*Rule 10*/ 
lecture :-
    stimulus_situation(visual),
    stimulus_response(analytical),
    verify(feedback_required).

/*Rule 12*/ 
lecture :-
    stimulus_situation(visual),
    stimulus_response(oral),
    verify(feedback_required).

/*Rule 13*/ 
lecture :-
    stimulus_situation(verbal),
    stimulus_response(analytical),
    verify(feedback_required).

/*Rule 14*/ 
role_play :-
    stimulus_situation(verbal),
    stimulus_response(oral),
    verify(feedback_required).

/* Rules on stimulus situation */
/*Rule 1*/
stimulus_situation(verbal) :-
    environment(papers);
    environment(manuals);
    environment(documents);
    environment(textbooks).

/*Rule 2*/
stimulus_situation(visual) :-
    environment(pictures);
    environment(illustrations);
    environment(photographs);
    environment(diagrams).

/*Rule 3*/
stimulus_situation(physical_object) :-
    environment(machines);
    environment(buildings);
    environment(tools).

/*Rule 4*/
stimulus_situation(symbolic) :-
    environment(numbers);
    environment(formulas);
    environment(computer_programs).

/*Rule 5*/
stimulus_response(oral) :-
    job(lecture);
    job(advising);
    job(counselling).

/*Rule 6*/
stimulus_response(hands_on) :-
    job(building);
    job(repairing);
    job(troubleshooting).

/*Rule 7*/
stimulus_response(documented) :-
    job(writing);
    job(typing);
    job(drawing).

/*Rule 8*/
stimulus_response(analytical) :-
    job(evaluating);
    job(reasoning);
    job(investigating).

/* Asking about environment, job type, feedback */
environment(X) :- verify(environment_is(X)).
job(X) :- verify(job_is(X)).

/* Asking questions */
ask(Question) :-
    write('Is the following true: '),
    write(Question),
    write('? (yes/no) '),
    read(Response),
    nl,
    ( (Response == yes ; Response == y)
      ->
       assert(yes(Question)) ;
       assert(no(Question)), fail).

:- dynamic yes/1, no/1.

/* Verifying user input */
verify(S) :-
   (yes(S) 
    ->
    true ;
    (no(S)
     ->
     fail ;
     ask(S))).

/* Undo all assertions */
undo :- retract(yes(_)), fail. 
undo :- retract(no(_)), fail.
undo.

