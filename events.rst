Profile Elements for Modeling Events
====================================

Historical Semantics
--------------------

Events exist only in the past. Alleged references to future events are either references to beliefs about events of a given type happening in the future (e.g., the belief that it will rain tomorrow), or commitments to perform events of a given type in the future (e.g., a medical appointment tomorrow).

Events are also existentially dependent entities, since they are both: manifestations of specific potentialities of endurants (e.g., a song is a manifestation of someone's capacity to sing; a flight is the manifestation of an entity's capacity to fly; an electric current is the manifestation of a conductor's disposition to conduct electricity); changes happening to specific endurants (e.g., singing is a set of changes happening to vocal cords; moving is a series of changes to an entity's spatial location).

Putting these two aspects together: whenever a particular event instantiates a type in a model, then not only is that event in the past (by definition) but also the entities it depends on must exist in that same past. Hence, the representation of events in a model requires the model to be interpreted with a historical semantics with a growing-block view of time, i.e., the relevant past continues to exist as new events and their participants are added to it.

Class Stereotypes
-----------------

.. figure:: diagrams/profile/event-classes.svg
   :align: center

   Fragment of the OntoUML Profile that defines class stereotypes for modeling events.


«event»
~~~~~~~

A class stereotyped as «event» is an whose instances are events, i.e., individuals that unfold in time by accumulating temporal parts, are manifestations of aspects, and exist only once they have occurred.

Events are immutable: they cannot change in any way since they necessarily belong to the past. Any apparent change in an event is a variation across its temporal parts rather than a change in the event itself.

In the philosophical literature, events are also commonly referred to as perdurants or occurrents.

Examples of «event» classes include *Soccer Match*, *Act of Composition*, *Presidential Election*, *Birth*, and *Death*.

.. figure:: diagrams/event-examples.svg
   :align: center

   Examples of classes categorized as «event».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

An «event» class can specialize classes decorated with any of:
«category», «mixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

An «event» class can be specialized by classes decorated with any of:
«subkind».

Constraints
^^^^^^^^^^^

A class decorated as «event» must have its ontological nature restricted to event.

.. code-block:: text

   context event
   inv eventRestrictedToEvent:
       self.restrictedTo->notEmpty()
       and self.restrictedTo->forAll(n | n = OntologicalNature::EVENT)

«historicalRole»
~~~~~~~~~~~~~~~~

A class stereotyped as «historicalRole» is an type that specializes a unique and classifies entities contingently in virtue of their participation in an event.

Unlike an ordinary «role», which classifies an individual only while a relational condition currently holds, a historical role is grounded in a past event and is therefore retained permanently once acquired: having participated in an event of the relevant type, an individual instantiates the historical role thereafter. For example, a *Person* is a *Hired Soccer Player* (a «role») only while employed by a club, but remains a *Soccer Match Player* (a «historicalRole») ever after having played in a match. Other examples include *Composer*, classifying a person who has participated in an *Act of Composition*, and *Tested Code*, classifying code that has participated in a *Test Execution*.

.. figure:: diagrams/historical-role.svg
   :align: center

   Examples of classes categorized as «historicalRole».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «historicalRole» class can specialize classes decorated with any of:
«kind», «collective», «quantity», «relator», «mode», «quality», «situation», «type», «subkind», «role», «historicalRole», «phase», «category», «mixin», «roleMixin», «historicalRoleMixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «historicalRole» class can be specialized by classes decorated with any of:
«role», «historicalRole».

Constraints
^^^^^^^^^^^

A class decorated as «historicalRole» must be connected, through a «participation» association, to a class whose extension may include events, with a minimum cardinality of one at the event end — reflecting that an instance of the historical role has mandatorily participated in an event of that type.

.. code-block:: text

   context historicalRole
   inv historicalRoleMustParticipateInEvent:
       self.ownedAttribute->exists(e |
           e.association->notEmpty()
           and e.association.oclIsKindOf(participation)
           and e.type.oclIsKindOf(OntoUMLClass)
           and e.type.oclAsType(OntoUMLClass).restrictedTo
                   ->exists(n | n = OntologicalNature::EVENT)
           and e.lower >= 1
       )

«historicalRoleMixin»
~~~~~~~~~~~~~~~~~~~~~

A class stereotyped as «historicalRoleMixin» is an that classifies entities contingently in virtue of their participation in a past event.

A historicalRoleMixin stands to «historicalRole» as «roleMixin» stands to «role»: it carries the same past-event-grounded classification, retained once acquired, but applies to entities that follow different principles of identity.

Examples include *Disaster Casualty*, which may classify the persons, buildings, and vehicles harmed in a *Natural Disaster*, and *Auctioned Item*, which may classify the paintings, properties, and vehicles sold in an *Auction*.

.. figure:: diagrams/historical-role-mixin.svg
   :align: center

   Examples of classes categorized as «historicalRoleMixin».

Allowed Supertypes
^^^^^^^^^^^^^^^^^^

A «historicalRoleMixin» class can specialize classes decorated with any of:
«category», «mixin», «roleMixin», «historicalRoleMixin», «phaseMixin».

Allowed Subtypes
^^^^^^^^^^^^^^^^

A «historicalRoleMixin» class can be specialized by classes decorated with any of:
«role», «historicalRole», «roleMixin», «historicalRoleMixin».

Association Stereotypes
-----------------------

.. figure:: diagrams/profile/event-associations.svg
   :align: center

   Fragment of the OntoUML Profile that defines association stereotypes for modeling events.


«historicalDependence»
~~~~~~~~~~~~~~~~~~~~~~

An association stereotyped as «historicalDependence» is one whose instances hold between two concrete individuals, a depender and a dependee, such that the depender could not have existed or occurred without the prior existence or occurrence of the dependee.

Historical dependencies can hold between endurants, between events, or between endurants and events. For example, *bornIn*, which holds between a person and a place; *descendsFrom*, which holds between a descendant and an ancestor; *createdBy*, which holds between an artifact and its creator; *causedBy*, which can hold between a goal and a kick, or between a birth and a conception (all events).

Participation, creation, and termination are specific types of historical dependence.

.. figure:: diagrams/historical-dependence.svg
   :align: center

   Examples of associations categorized as «historicalDependence».

Allowed Ends
^^^^^^^^^^^^

- **Dependent End:** The type of the dependent end of an «historicalDependence» must be a class that can only be instantiated by either endurants or events, i.e. a class whose ``restrictedTo`` is a non-empty subset of endurant natures set or ``EVENT``.

- **Dependee End:** The type of the dependee end of an «historicalDependence» must be a class that can only be instantiated by either endurants or events, i.e. a class whose ``restrictedTo`` is a non-empty subset of endurant natures set or ``EVENT``.

Constraints
^^^^^^^^^^^

An association stereotyped as «historicalDependence» whose dependent end is connected to an OntoUML class that has ``restrictedTo`` set to ``EVENT`` must have its dependee end connected to an OntoUML class that has ``restrictedTo`` set to ``EVENT``.

.. code-block:: text

   context historicalDependence
   inv historicalDependenceEventDependentRequiresEventDependee:
       let d : Type = self.memberEnd->at(1).type in
       let e : Type = self.memberEnd->at(2).type in
       self.memberEnd->size() = 2
       and d.oclIsKindOf(OntoUMLClass)
       and e.oclIsKindOf(OntoUMLClass)
       and
       (
           (d.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
           and d.oclAsType(OntoUMLClass).restrictedTo
                   ->forAll(n | n = OntologicalNature::EVENT))
           implies
           (e.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
           and e.oclAsType(OntoUMLClass).restrictedTo
                   ->forAll(n | n = OntologicalNature::EVENT))
       )

«participation»
~~~~~~~~~~~~~~~

An association stereotyped as «participation» is an existential dependence whose instances connect an event to an object. The event is a manifestation of an aspect inhering in the object, or is composed of such manifestations.

Examples include *Brutus* participating in *Caesar's Assassination*, a *Person* participating in an *Act of Composition* while playing the role of composer, and a *Soccer Player* (or a *Referee*) participating in a *Soccer Match*.

.. figure:: diagrams/participation.svg
   :align: center

   Examples of associations categorized as «participation».

Allowed Ends
^^^^^^^^^^^^

- **Event End:** The type of the event end of a «participation» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Participant End:** The type of the participant end of a «participation» must be a class that can only be instantiated by endurants, i.e. a class whose ``restrictedTo`` is a non-empty subset of the object natures.

«creation»
~~~~~~~~~~

An association stereotyped as «creation» is a «participation» whose instances connect an event to an endurant that begins to exist because of the event's occurrence.

Examples include a *Song* created in a *Music Composition*, a *Person* created by a *Birth*, and a *Book* created by a *Writing* event.

.. figure:: diagrams/creation.svg
   :align: center

   Examples of associations categorized as «creation».

Allowed Ends
^^^^^^^^^^^^

- **Event End:** The type of the event end of a «creation» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Created End:** The type of the created end of a «creation» must be a class that can only be instantiated by endurants, i.e. a class whose ``restrictedTo`` is a non-empty subset of the endurant natures.

«termination»
~~~~~~~~~~~~~

An association stereotyped as «termination» is a «participation» whose instances connect an event to an endurant, such that the endurant ceases to exist because of the occurrence of the event.

Under the historical semantics adopted for events in this module of the profile, a terminated endurant is not removed from the universe of discourse; rather, it ceases to exist in the present, and the event marks its transition into a phase capturing its post-termination state, as when a *Legislation Repeal* terminates a *Piece of Legislation*, which thereafter instantiates the phase *Repealed Piece of Legislation*.

Additional examples include a *Divorce* terminating a *Marriage* and a *Death* terminating a *Person*.

.. figure:: diagrams/termination.svg
   :align: center

   Examples of associations categorized as «termination».

Allowed Ends
^^^^^^^^^^^^

- **Event End:** The type of the event end of a «termination» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Terminated End:** The type of the terminated end of a «termination» must be a class that can only be instantiated by endurants, i.e. a class whose ``restrictedTo`` is a non-empty subset of the endurant natures.

«manifestation»
~~~~~~~~~~~~~~~

An association stereotyped as «manifestation» is one whose instances connect an aspect to an event, such that the event materializes the potentiality represented by that aspect, i.e., the dispositional dimension of that aspect.

Examples include *Electrical Conductivity* manifested in a *Current Flow*, *Fragility* manifested in a *Breaking*, and a *Skill* manifested in a *Performance*.

.. figure:: diagrams/manifestation.svg
   :align: center

   Examples of associations categorized as «manifestation».

Allowed Ends
^^^^^^^^^^^^

- **Manifested End:** The type of the manifested end of a «manifestation» must be a class that can only be instantiated by modes, i.e. a class whose ``restrictedTo`` is a non-empty subset of ``INTRINSIC_MODE, EXTRINSIC_MODE``.

- **Event End:** The type of the event end of a «manifestation» must be a class that can only be instantiated by events, i.e., a class whose ``restrictedTo`` is exactly ``EVENT``.

«change»
~~~~~~~~

An association stereotyped as «change» is a «participation» whose instances connect an event to an endurant that changes because of the event's occurrence, i.e., an endurant that acquires or loses properties as a result of the event.

Unlike a «creation» or a «termination», which mark the boundaries of an endurant's existence, a «change» presupposes that the changed endurant exists both before and after the event. The event marks the endurant's transition between states, which may be captured as a change in the values of its attributes, in the aspects that inhere in it, or in the phases it instantiates, as when a *Promotion* changes an *Employee*, who thereafter instantiates the phase *Senior Employee*.

Additional examples include a *Repainting* changing the color of a *Car*, a *Legislation Amendment* changing a *Piece of Legislation*, and a *Medical Treatment* changing a *Patient*.

.. figure:: diagrams/change.svg
   :align: center

   Examples of associations categorized as «change».

Allowed Ends
^^^^^^^^^^^^

- **Event End:** The type of the event end of a «change» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Changed End:** The type of the changed end of a «change» must be a class that can only be instantiated by endurants, i.e. a class whose ``restrictedTo`` is a non-empty subset of the endurant natures.

«structural»
~~~~~~~~~~~~

An association stereotyped as «structural» is a parthood association whose instances connect an event (the part) to a larger event (the whole) to whose very definition that part belongs, i.e., a structure-dependent part of the whole.

Examples include a *Goal* as a structural part of a *Soccer Match*, a *Soccer Match* as a structural part of a *Soccer Championship*, and a *Test Execution* as a structural part of a *Testing Process*.

.. figure:: diagrams/structural.svg
   :align: center

   Examples of associations categorized as «structural».

Allowed Ends
^^^^^^^^^^^^

- **Part End:** The type of the part end of a «structural» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Whole End:** The type of the whole end of a «structural» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

«temporal»
~~~~~~~~~~

An association stereotyped as «temporal» is a parthood whose instances connect an event (the part) to a larger event (the whole) of which it is a temporal segment, projected out of the whole by an external temporal frame of reference and maximal with respect to the time interval under consideration.

Examples include the *First Half* as a temporal part of a *Soccer Match*, a *Morning Session* as a temporal part of a *Conference*, and the *Afternoon Segment* as a temporal part of a *Meeting*.

.. figure:: diagrams/temporal.svg
   :align: center

   Examples of associations categorized as «temporal».

Allowed Ends
^^^^^^^^^^^^

- **Segment End:** The type of the segment end of a «temporal» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Whole End:** The type of the whole end of a «temporal» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

«participational»
~~~~~~~~~~~~~~~~~

An association stereotyped as «participational» is a parthood whose instances connect two events, a part and a whole, such that the part is maximal with respect to its exclusive dependence on a single endurant. Thus, there is no other part of the event that is exclusively dependent on the same endurant.

Examples include a *Player Participation* as a participational part of a *Soccer Match*, a *Composer Participation* as a participational part of an *Act of Composition*, and *John's Participation* as a participational part of a *Meeting*.

.. figure:: diagrams/participational.svg
   :align: center

   Examples of associations categorized as «participational».

Allowed Ends
^^^^^^^^^^^^

- **Portion End:** The type of the portion end of a «participational» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

- **Whole End:** The type of the whole end of a «participational» must be a class that can only be instantiated by events, i.e. a class whose ``restrictedTo`` is exactly ``EVENT``.

Property Stereotypes
--------------------

.. figure:: diagrams/profile/event-properties.svg
   :align: center

   Fragment of the OntoUML Profile that defines property stereotypes for modeling events.


«begin»
~~~~~~~

A property stereotyped as «begin» is one whose value, on each concrete individual in the extension of its owning class, is the instant at which that individual begins to exist: for an endurant, when it comes into existence; for an event, when it starts to occur; for a situation, when it begins to obtain.

The attribute's type is application-dependent and reflects the temporal granularity required by the model: it is either a datatype or, when time instants are represented as individuals, a class of abstract individuals. Begin points are immutable. When an individual's existence is instantaneous, as for punctual events, a single attribute may be stereotyped with both «begin» and «end».

Examples include a ``kickOff`` attribute of *Soccer Match*, a ``dateOfBirth`` attribute of *Person*, and an ``instant`` attribute of an instantaneous *Payment* stereotyped with both «begin» and «end».

.. figure:: diagrams/begin.svg
   :align: center

   When an individual began.

Constraints
^^^^^^^^^^^

A property decorated as «begin» must be owned by a class that can only be instantiated by concrete individuals, i.e., a class whose ``restrictedTo`` is a non-empty set excluding ``TYPE`` and ``ABSTRACT``.

.. code-block:: text

   context begin
   inv beginOwnedByConcreteIndividualClass:
       self.owner.oclIsKindOf(OntoUMLClass)
       and self.owner.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
       and self.owner.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
           n <> OntologicalNature::TYPE
           and n <> OntologicalNature::ABSTRACT
       )

A property decorated as «begin» must be read-only.

.. code-block:: text

   context begin
   inv beginIsReadOnly:
       self.isReadOnly = true

A property decorated as «begin» must be typed by a datatype or by a class that can only be instantiated by abstract individuals, i.e., a class whose ``restrictedTo`` is ``ABSTRACT``. In either case, the type is expected to represent a temporal value space.

.. code-block:: text

   context begin
   inv beginTypedByDatatypeOrAbstractClass:
       self.type->notEmpty()
       and (
           self.type.oclIsKindOf(DataType)
           or (
               self.type.oclIsKindOf(OntoUMLClass)
               and self.type.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
               and self.type.oclAsType(OntoUMLClass).restrictedTo
                       ->forAll(n | n = OntologicalNature::ABSTRACT)
           )
       )

«end»
~~~~~

A property stereotyped as «end» is one whose value, on each concrete individual in the extension of its owning class, is the instant at which that individual an end point: for an endurant, when it ceases to exist; for an event, when it finishes occurring; for a situation, when it ceases to obtain.

An end point cannot precede the corresponding begin point and, once acquired, is immutable. A currently existing endurant has no end point yet, so an «end» attribute on an endurant class should have a lower-bound multiplicity of zero. An attribute stereotyped with both «begin» and «end» represents individuals whose begin and end points coincide.

Examples include a ``finalWhistle`` attribute of *Soccer Match*, a ``dateOfDeath`` attribute of *Person*, and the ``instant`` attribute of an instantaneous *Payment* stereotyped with both «begin» and «end».

.. figure:: diagrams/end.svg
   :align: center

   When an individual ceased.

Constraints
^^^^^^^^^^^

A property decorated as «end» must be owned by a class that can only be instantiated by concrete individuals, i.e., a class whose ``restrictedTo`` is a non-empty set excluding ``TYPE`` and ``ABSTRACT``.

.. code-block:: text

   context end
   inv endOwnedByConcreteIndividualClass:
       self.owner.oclIsKindOf(OntoUMLClass)
       and self.owner.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
       and self.owner.oclAsType(OntoUMLClass).restrictedTo->forAll(n |
           n <> OntologicalNature::TYPE
           and n <> OntologicalNature::ABSTRACT
       )

A property decorated as «end» must be typed by a datatype or by a class that can only be instantiated by abstract individuals, i.e., a class whose ``restrictedTo`` is ``ABSTRACT``. In either case, the type is expected to represent a temporal value space.

.. code-block:: text

   context end
   inv endTypedByDatatypeOrAbstractClass:
       self.type->notEmpty()
       and (
           self.type.oclIsKindOf(DataType)
           or (
               self.type.oclIsKindOf(OntoUMLClass)
               and self.type.oclAsType(OntoUMLClass).restrictedTo->notEmpty()
               and self.type.oclAsType(OntoUMLClass).restrictedTo
                       ->forAll(n | n = OntologicalNature::ABSTRACT)
           )
       )
