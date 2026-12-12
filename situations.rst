Profile Elements for Modeling Situations
========================================

Class Stereotypes
-----------------

.. figure:: diagrams/profile/situation-classes.svg
   :align: center

   Fragment of the OntoUML Profile that defines class stereotypes for modeling situations.


«situation»
~~~~~~~~~~~

A class stereotyped as «situation» is a whose instances are particular configurations of a part of reality which can be understood as a whole and in which entities stand in relations.

Situations are the entities that trigger events and that events bring about: a situation activates the dispositions whose manifestation is an event, and the occurrence of an event results in a new situation.

Examples of «situation» include the class *Hazardous Gas Concentration*, whose instances are configurations in which the concentration of a flammable gas in an enclosed space exceeds a safety threshold, potentially triggering an *Explosion* event; *Checkmate*, whose instances are board configurations in which a king stands in an attacked position from which no legal move can remove it; *Loan Default*, whose instances are configurations in which a borrower has failed to meet a payment obligation towards a lender by its due date, triggering events such as *Contract Termination* or *Collateral Seizure*; and *Quorum Met*, whose instances are configurations in which the number of members present in an assembly meets the minimum required for deliberation, enabling *Voting* events to occur.

.. figure:: diagrams/situation-examples.svg
   :align: center

   Examples of classes categorized as «situation».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «situation» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «situation» class can be specialized by classes decorated with any of:
«subkind», «phase».

Constraints
^^^^^^^^^^^

The following invariants apply to classes stereotyped as «situation»:

A class decorated as «situation» must have its ontological nature restricted to situation.

.. code-block:: text

   context situation
   inv situationRestrictedToSituation:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::SITUATION)

Association Stereotypes
-----------------------

.. figure:: diagrams/profile/situation-associations.svg
   :align: center

   Fragment of the OntoUML Profile that defines association stereotypes for modeling situations.


«triggering»
~~~~~~~~~~~~

An association stereotyped as «triggering» is one whose instances connect a situation to an event that is the manifestation of dispositions activated by that situation.

Strictly speaking, the situation that triggers an event is the maximal situation satisfying all the conditions that are jointly necessary and sufficient for the activation of the dispositions the event manifests. In a «triggering» association, however, the situation type may be one whose instances capture only the domain-relevant portion of these conditions; each such situation is understood as an (improper) part of the maximal situation that triggers the event.

Examples include a *Hazardous Gas Concentration* triggering an *Explosion*, which manifests the flammability of the gas; a *Loan Default* triggering a *Collateral Seizure*, which manifests the legal power the loan contract confers on the lender; and a *Checkmate* triggering the *Match Ending*, which manifests normative dispositions grounded in the rules of chess.

.. figure:: diagrams/triggering.svg
   :align: center

   Examples of associations categorized as «triggering».

Allowed Ends
^^^^^^^^^^^^

- **Situation End:** The type of the situation end of a «triggering» must be a class that can only be instantiated by situations, i.e. a class whose ``restrictedTo`` is exactly ``SITUATION``.

- **Event End:** The type of the event end of a «triggering» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

«bringingAbout»
~~~~~~~~~~~~~~~

An association stereotyped as «bringingAbout» is one whose instances connect an event to a situation that, as an effect of the event's occurrence, begins to obtain at the instant the event ends.

As with «triggering», the situation an event brings about is, strictly speaking, maximal — it embodies all the effects of the event's occurrence — but a «bringingAbout» association may connect an event type to a situation type whose instances capture only the domain-relevant effects, each understood as an (improper) part of that maximal situation.

Examples include a *Gas Leak* bringing about a *Hazardous Gas Concentration*, which may in turn trigger an *Explosion*; a *Final Loan Payment* bringing about a *Settled Debt*; and a *Checkmating Move* bringing about a *Checkmate*.

Together, «triggering» and «bringingAbout» ground causation between events: an event causes another when it brings about a situation that triggers the latter. Chains of these associations thereby represent causal chains, which in turn ground historical dependence between events.

.. figure:: diagrams/bringing-about.svg
   :align: center

   Examples of associations categorized as «bringingAbout».

Allowed Ends
^^^^^^^^^^^^

- **Event End:** The type of the event end of a «bringingAbout» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Situation End:** The type of the situation end of a «bringingAbout» must be a class that can only be instantiated by situations, i.e. a class whose ``restrictedTo`` is exactly ``SITUATION``.

«presence»
~~~~~~~~~~

An association stereotyped as «presence» is one whose instances connect a situation to an entity that stands in a relation exemplified in the situation.

Examples of «presence» include the association between *Hazardous Gas Concentration* and *Flammable Gas*, whose instances connect a hazardous concentration situation to the portion of gas whose concentration in the enclosed space exceeds the safety threshold; the association between *Checkmate* and *King*, whose instances connect a checkmate situation to the king that stands in an attacked position from which no legal move can remove it; the association between *Loan Default* and *Loan*, whose instances connect a default situation to the loan whose payment obligation the borrower has failed to meet by its due date; and the association between *Quorum Met* and *Assembly Member*, whose instances connect a quorum situation to each member whose presence counts towards the minimum required for deliberation.

.. figure:: diagrams/presence.svg
   :align: center

   Examples of associations categorized as «presence».

Allowed Ends
^^^^^^^^^^^^

- **Situation End:** The type of the situation end of a «presence» must be a class that can only be instantiated by situations, i.e. a class whose ``restrictedTo`` is exactly ``SITUATION``.

- **Entity End:** The type of the entity end of a «presence» can be any class.
