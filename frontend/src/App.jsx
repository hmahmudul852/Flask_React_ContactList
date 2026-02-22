import { useState, useEffect } from "react"; // React hooks
import ContactList from "./ContactList"; // Contact list component
import "./App.css"; // App styles
import ContactForm from "./ContactForm"; // Contact form component

function App() {
  // State for contacts, modal visibility, and the contact being edited/created
  const [contacts, setContacts] = useState([]);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [currentContact, setCurrentContact] = useState({});

  // Fetch contacts on mount
  useEffect(() => {
    fetchContacts();
  }, []);

  // Fetch all contacts from backend
  const fetchContacts = async () => {
    const response = await fetch("http://127.0.0.1:5000/contacts");
    const data = await response.json();
    setContacts(data.contacts);
  };

  // Close modal and reset current contact
  const closeModal = () => {
    setIsModalOpen(false);
    setCurrentContact({});
  };

  // Open modal for creating a new contact
  const openCreateModal = () => {
    if (!isModalOpen) setIsModalOpen(true);
  };

  // Open modal for editing an existing contact
  const openEditModal = (contact) => {
    if (isModalOpen) return;
    setCurrentContact(contact);
    setIsModalOpen(true);
  };

  // Callback after create/update/delete to refresh list and close modal
  const onUpdate = () => {
    closeModal();
    fetchContacts();
  };

  return (
    <>
      {/* Contact list with update and delete actions */}
      <ContactList contacts={contacts} updateContact={openEditModal} updateCallback={onUpdate} />
      <button onClick={openCreateModal}>Create New Contact</button>
      {/* Modal for create/edit contact */}
      {isModalOpen && (
        <div className="modal">
          <div className="modal-content">
            <span className="close" onClick={closeModal}>&times;</span>
            <ContactForm existingContact={currentContact} updateCallback={onUpdate} />
          </div>
        </div>
      )}
    </>
  );
}

export default App;
